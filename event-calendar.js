"use strict";

const monthSelector = document.querySelector("#event-month");
const previousMonth = document.querySelector("#previous-month");
const nextMonth = document.querySelector("#next-month");
const calendarDays = document.querySelector("#calendar-days");
const eventDetails = document.querySelector("#event-details");
const eventHeading = document.querySelector("#event-details-heading");
const monthNames = [
  "January", "February", "March", "April", "May", "June",
  "July", "August", "September", "October", "November", "December",
];

function showEvents(dateKey, dateLabel) {
  eventHeading.textContent = dateLabel;
  const list = document.createElement("ul");
  for (const name of eventsByDate[dateKey]) {
    const item = document.createElement("li");
    item.textContent = name;
    list.append(item);
  }
  eventDetails.replaceChildren(list);
}

function renderCalendar() {
  const [year, month] = monthSelector.value.split("-").map(Number);
  const firstWeekday = new Date(year, month - 1, 1).getDay();
  const daysInMonth = new Date(year, month, 0).getDate();
  calendarDays.replaceChildren();
  eventHeading.textContent = "Event details";
  eventDetails.textContent = "Hover over, focus, or select a marked date to see its recorded events.";

  for (let i = 0; i < firstWeekday; i++) {
    const blank = document.createElement("span");
    blank.setAttribute("aria-hidden", "true");
    calendarDays.append(blank);
  }

  for (let day = 1; day <= daysInMonth; day++) {
    const dateKey = `${year}-${String(month).padStart(2, "0")}-${String(day).padStart(2, "0")}`;
    const dateLabel = `${monthNames[month - 1]} ${day}, ${year}`;
    const events = eventsByDate[dateKey];
    if (events) {
      const button = document.createElement("button");
      button.type = "button";
      button.className = "calendar-event-day";
      button.textContent = day;
      button.setAttribute("aria-label", `${dateLabel}: ${events.length} recorded ${events.length === 1 ? "event" : "events"}`);
      button.setAttribute("aria-describedby", "event-details-heading event-details");
      button.addEventListener("mouseenter", () => showEvents(dateKey, dateLabel));
      button.addEventListener("focus", () => showEvents(dateKey, dateLabel));
      button.addEventListener("click", () => showEvents(dateKey, dateLabel));
      calendarDays.append(button);
    } else {
      const date = document.createElement("span");
      date.className = "calendar-day";
      date.textContent = day;
      date.setAttribute("aria-label", `${dateLabel}: no recorded event`);
      calendarDays.append(date);
    }
  }
  previousMonth.disabled = monthSelector.selectedIndex === 0;
  nextMonth.disabled = monthSelector.selectedIndex === monthSelector.options.length - 1;
}

for (let year = 2011; year <= 2012; year++) {
  for (let month = 1; month <= 12; month++) {
    const option = document.createElement("option");
    option.value = `${year}-${String(month).padStart(2, "0")}`;
    option.textContent = `${monthNames[month - 1]} ${year}`;
    monthSelector.append(option);
  }
}

monthSelector.addEventListener("change", renderCalendar);
previousMonth.addEventListener("click", () => {
  monthSelector.selectedIndex--;
  renderCalendar();
});
nextMonth.addEventListener("click", () => {
  monthSelector.selectedIndex++;
  renderCalendar();
});
renderCalendar();
