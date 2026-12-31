"use strict";
(() => {
  const $ = (q, node = document) => node.querySelector(q);
  const $$ = (q, node = document) => [...node.querySelectorAll(q)];
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if ("IntersectionObserver" in window && !reduced) {
    document.documentElement.classList.add("js");
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add("in-view");
          observer.unobserve(entry.target);
        }
      });
    }, {rootMargin: "0px 0px 32px 0px", threshold: 0.05});
    $$(".reveal").forEach(el => observer.observe(el));
  }

  const nav = $("#site-nav"), menu = $("#menu-toggle");
  const closeMenu = (restoreFocus = false) => {
    nav.classList.remove("open");
    menu.setAttribute("aria-expanded", "false");
    menu.setAttribute("aria-label", "Open navigation");
    if (restoreFocus) menu.focus();
  };
  if (nav && menu) {
    menu.addEventListener("click", () => {
      if (menu.getAttribute("aria-expanded") === "true") closeMenu();
      else {
        nav.classList.add("open");
        menu.setAttribute("aria-expanded", "true");
        menu.setAttribute("aria-label", "Close navigation");
      }
    });
    $$("a", nav).forEach(link => link.addEventListener("click", () => closeMenu()));
    document.addEventListener("keydown", e => {
      if (e.key === "Escape" && menu.getAttribute("aria-expanded") === "true") closeMenu(true);
    });
    document.addEventListener("click", e => {
      if (menu.getAttribute("aria-expanded") === "true" && !nav.contains(e.target) && !menu.contains(e.target)) closeMenu();
    });
    window.matchMedia("(min-width: 941px)").addEventListener("change", e => {if (e.matches) closeMenu();});
  }

  const marquee = $(".marquee-toggle");
  if (marquee) {
    if (!reduced) marquee.hidden = false;
    marquee.addEventListener("click", () => {
      const paused = marquee.getAttribute("aria-pressed") !== "true";
      marquee.setAttribute("aria-pressed", String(paused));
      marquee.setAttribute("aria-label", paused ? "Resume marquee animation" : "Pause marquee animation");
      marquee.textContent = paused ? "▶" : "Ⅱ";
      marquee.closest(".marquee-bar").classList.toggle("is-paused", paused);
    });
  }

  // Sample timetable filters. All rows are rendered locally in HTML.
  const dayButtons = $$("[data-day-filter]"), classFilter = $("#class-filter");
  if (dayButtons.length && classFilter) {
    const rows = $$(".class-row");
    const weekdays = {Mon:"Monday", Tue:"Tuesday", Wed:"Wednesday", Thu:"Thursday", Fri:"Friday", Sat:"Saturday", Sun:"Sunday"};
    let day = "Mon";
    const renderSchedule = () => {
      const kind = classFilter.value;
      let count = 0;
      rows.forEach(row => {
        const show = row.dataset.day === day && (kind === "All" || row.dataset.type === kind);
        row.hidden = !show;
        if (show) count++;
      });
      $("#schedule-empty").hidden = count > 0;
      $("#schedule-result").textContent = "Showing " + count + " " + weekdays[day] + " " + (count === 1 ? "session." : "sessions.");
      dayButtons.forEach(btn => btn.setAttribute("aria-pressed", String(btn.dataset.dayFilter === day)));
    };
    dayButtons.forEach(btn => btn.addEventListener("click", () => {day = btn.dataset.dayFilter; renderSchedule();}));
    classFilter.addEventListener("change", renderSchedule);
    renderSchedule();
  }

  // Illustrative prices only (no payment integration).
  const billingButtons = $$("[data-billing-select]");
  if (billingButtons.length) {
    const fmt = new Intl.NumberFormat("en-IN");
    function setBilling(interval) {
      const annual = interval === "annual";
      billingButtons.forEach(btn => btn.setAttribute("aria-pressed", String(btn.dataset.billingSelect === interval)));
      $$("[data-month][data-year]").forEach(price => {
        price.textContent = "₹" + fmt.format(Number(annual ? price.dataset.year : price.dataset.month));
      });
      $$("[data-interval]").forEach(el => el.textContent = annual ? "/ year" : "/ month");
      $$("[data-billing]").forEach(el => el.textContent = annual ? "Example annual payment" : "Example monthly pricing");
      $$(".plan-action").forEach(el => {
        const href = new URL(el.getAttribute("href"), window.location.href);
        href.searchParams.set("billing", interval);
        el.href = "contact.html?" + href.searchParams.toString();
      });
      $("#billing-status").textContent = "Showing sample " + (annual ? "annual" : "monthly") + " prices. No payment is taken.";
    }
    billingButtons.forEach(btn => btn.addEventListener("click", () => setBilling(btn.dataset.billingSelect)));
  }

  // Gallery category filters and keyboard-accessible enlarged photo dialog.
  const galleryButtons = $$("[data-gallery-filter]");
  const allGalleryCards = $$("[data-gallery-type]");
  const galleryDialog = $("#gallery-dialog");
  if (galleryButtons.length && galleryDialog) {
    let group = allGalleryCards, index = 0, trigger = null;
    const setCurrent = (newIndex) => {
      index = (newIndex + group.length) % group.length;
      const btn = $("[data-gallery-open]", group[index]);
      const enlarged = $("#lightbox-image");
      enlarged.src = btn.dataset.img;
      enlarged.alt = $("img", btn).alt;
      $("#lightbox-title").textContent = btn.dataset.title;
      $("#lightbox-count").textContent = (index + 1) + " of " + group.length;
      $("#lightbox-prev").disabled = group.length < 2;
      $("#lightbox-next").disabled = group.length < 2;
    };
    galleryButtons.forEach(btn => btn.addEventListener("click", () => {
      const category = btn.dataset.galleryFilter;
      group = allGalleryCards.filter(card => {
        const show = category === "All" || card.dataset.galleryType === category;
        card.hidden = !show;
        return show;
      });
      galleryButtons.forEach(b => b.setAttribute("aria-pressed", String(b === btn)));
      $("#gallery-count").textContent = group.length + " example " + (group.length === 1 ? "image" : "images");
    }));
    allGalleryCards.forEach(card => {
      const btn = $("[data-gallery-open]",card);
      btn.addEventListener("click", () => {
        trigger = btn;
        setCurrent(group.indexOf(card));
        galleryDialog.showModal();
        $("#lightbox-close").focus();
      });
    });
    $("#lightbox-close").addEventListener("click", () => galleryDialog.close());
    $("#lightbox-prev").addEventListener("click", () => setCurrent(index - 1));
    $("#lightbox-next").addEventListener("click", () => setCurrent(index + 1));
    galleryDialog.addEventListener("click", e => {if (e.target === galleryDialog) galleryDialog.close();});
    galleryDialog.addEventListener("keydown", e => {
      if (e.key === "ArrowLeft" || e.key === "ArrowRight") {
        e.preventDefault();
        setCurrent(index + (e.key === "ArrowLeft" ? -1 : 1));
      }
    });
    galleryDialog.addEventListener("close", () => {if (trigger) trigger.focus();});
  }

  // No server, network calls, payment, storage or data sharing.
  const form = $("#trial-form");
  if (form) {
    const query = new URLSearchParams(location.search);
    ["program","day","time","plan"].forEach(key => {
      const select = $("#trial-" + key);
      if (select && [...select.options].some(o => o.value === query.get(key))) select.value = query.get(key);
    });
    const result = $("#trial-result"), name = $("#trial-name");
    name.addEventListener("input", () => name.setCustomValidity(""));
    form.addEventListener("submit", e => {
      e.preventDefault();
      if (!name.value.trim()) {
        name.setCustomValidity("Enter a sample first name.");
        name.reportValidity();
        return;
      }
      if (!form.reportValidity()) return;
      const data = new FormData(form);
      result.replaceChildren();
      const badge = document.createElement("span");
      badge.className = "tag";
      badge.textContent = "Preview only · Nothing sent";
      const h = document.createElement("h3");
      h.textContent = "Your sample trial enquiry";
      const p = document.createElement("p");
      p.textContent = "This is how a gym could receive an enquiry. No data has been collected and no visit is booked.";
      const dl = document.createElement("dl");
      const days = {Mon:"Monday", Tue:"Tuesday", Wed:"Wednesday", Thu:"Thursday", Fri:"Friday", Sat:"Saturday", Sun:"Sunday"};
      const billing = query.get("billing"), plan = data.get("plan");
      [["Example name", data.get("name").trim()],["Training interest",data.get("program")],
        ["Preferred visit",days[data.get("day")]+" · "+data.get("time")],
        ["Experience",data.get("level")],["Membership",plan ? plan + (["annual","monthly"].includes(billing) ? " · "+billing : "") : "Exploring options"]].forEach(([label,value]) => {
        const row = document.createElement("div");
        const dt = document.createElement("dt"), dd = document.createElement("dd");
        dt.textContent = label;
        dd.textContent = value;
        row.append(dt,dd);
        dl.append(row);
      });
      const reset = document.createElement("button");
      reset.type = "button";
      reset.className = "btn btn-outline";
      reset.textContent = "Start another preview";
      reset.addEventListener("click", () => {form.reset(); name.setCustomValidity(""); result.hidden = true; result.replaceChildren(); name.focus();});
      result.append(badge,h,p,dl,reset);
      result.hidden = false;
      result.focus();
      result.scrollIntoView({behavior: reduced ? "auto" : "smooth", block:"nearest"});
    });
    // Disabled in raw HTML, hence no interaction or submission if JS is unavailable.
    $("#trial-fields").disabled = false;
  }
})();
