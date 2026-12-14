/**
 * QuoteNest Frontend Controller
 * Communicates strictly with Flask backend routes (/api/quote and /api/history).
 * Uses safe DOM creation and textContent to prevent XSS.
 */

const generateBtn = document.getElementById("generate-quote-btn");
const btnSpinner = document.getElementById("btn-spinner");
const btnText = document.getElementById("btn-text");
const quoteCard = document.getElementById("quote-card");
const quoteLoading = document.getElementById("quote-loading");
const quoteTextEl = document.getElementById("quote-text");
const quoteAuthorEl = document.getElementById("quote-author");
const statusFeedbackEl = document.getElementById("status-feedback");

const historyListEl = document.getElementById("history-list");
const historyEmptyEl = document.getElementById("history-empty");
const historyErrorEl = document.getElementById("history-error");

const navToggle = document.getElementById("nav-toggle");
const primaryNav = document.getElementById("primary-nav");

let isFetchingQuote = false;

/**
 * Toggle loading state on the main quote card and button to prevent duplicate clicks.
 */
function setLoadingState(loading) {
  isFetchingQuote = loading;
  generateBtn.disabled = loading;
  quoteCard.setAttribute("aria-busy", String(loading));
  quoteLoading.classList.toggle("hidden", !loading);
  btnSpinner.classList.toggle("hidden", !loading);
  btnText.textContent = loading ? "Generating..." : "Generate New Quote";
}

/**
 * Display a friendly status badge/message on the quote card.
 */
function setFeedbackMessage(message, type) {
  if (!message) {
    statusFeedbackEl.textContent = "";
    statusFeedbackEl.className = "status-feedback hidden";
    return;
  }

  statusFeedbackEl.textContent = message;
  statusFeedbackEl.className = `status-feedback ${type || ""}`.trim();
}

/**
 * Format SQLite UTC timestamp into a readable local date & time string.
 */
function formatFetchedAt(rawTimestamp) {
  if (!rawTimestamp) {
    return "Just now";
  }

  // SQLite CURRENT_TIMESTAMP produces "YYYY-MM-DD HH:MM:SS" in UTC
  const normalized = rawTimestamp.includes("T")
    ? rawTimestamp
    : `${rawTimestamp.replace(" ", "T")}Z`;
  const parsed = new Date(normalized);

  if (Number.isNaN(parsed.getTime())) {
    return String(rawTimestamp);
  }

  return parsed.toLocaleString(undefined, {
    dateStyle: "medium",
    timeStyle: "short",
  });
}

/**
 * Render the latest 10 history items safely using DOM elements and textContent.
 */
function renderHistory(items) {
  historyListEl.textContent = "";
  historyErrorEl.classList.add("hidden");
  historyErrorEl.textContent = "";

  if (!Array.isArray(items) || items.length === 0) {
    historyEmptyEl.classList.remove("hidden");
    return;
  }

  historyEmptyEl.classList.add("hidden");

  items.forEach((entry) => {
    const article = document.createElement("article");
    article.className = "history-item";

    const quoteP = document.createElement("p");
    quoteP.className = "history-quote";
    quoteP.textContent = `“${entry.quote}”`;

    const metaDiv = document.createElement("div");
    metaDiv.className = "history-meta";

    const authorSpan = document.createElement("span");
    authorSpan.className = "history-author";
    authorSpan.textContent = entry.author || "Unknown";

    const timeSpan = document.createElement("time");
    timeSpan.className = "history-timestamp";
    timeSpan.dateTime = entry.fetched_at || "";
    timeSpan.textContent = formatFetchedAt(entry.fetched_at);

    metaDiv.appendChild(authorSpan);
    metaDiv.appendChild(timeSpan);

    article.appendChild(quoteP);
    article.appendChild(metaDiv);

    historyListEl.appendChild(article);
  });
}

/**
 * Fetch the latest 10 quotes from Flask (GET /api/history).
 */
async function loadHistory() {
  try {
    const response = await fetch("/api/history", { method: "GET" });
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "Unable to load quote history.");
    }

    renderHistory(data.history || []);
  } catch (err) {
    historyErrorEl.textContent =
      err.message || "Could not load quote history right now.";
    historyErrorEl.classList.remove("hidden");
  }
}

/**
 * Request a new quote from Flask (POST /api/quote), update the quote card,
 * and refresh the history section.
 */
async function handleGenerateQuote() {
  if (isFetchingQuote) {
    return;
  }

  setLoadingState(true);
  setFeedbackMessage("", "");

  try {
    const response = await fetch("/api/quote", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
    });

    const data = await response.json();

    if (!response.ok || data.status === "error") {
      setFeedbackMessage(
        data.error || "Unable to fetch a new quote right now. Existing history is safe.",
        "error"
      );
      return;
    }

    quoteTextEl.textContent = `“${data.quote}”`;
    quoteAuthorEl.textContent = `— ${data.author}`;

    if (data.status === "duplicate") {
      setFeedbackMessage(
        data.message || "Duplicate quote skipped—already in history.",
        "duplicate"
      );
    } else {
      setFeedbackMessage(
        data.message || "Saved to your quote history.",
        "saved"
      );
      await loadHistory();
    }
  } catch (err) {
    setFeedbackMessage(
      "Network error while contacting QuoteNest server. Please try again.",
      "error"
    );
  } finally {
    setLoadingState(false);
  }
}

// Mobile menu toggle
if (navToggle && primaryNav) {
  navToggle.addEventListener("click", () => {
    const expanded = navToggle.getAttribute("aria-expanded") === "true";
    navToggle.setAttribute("aria-expanded", String(!expanded));
    primaryNav.classList.toggle("open", !expanded);
  });

  primaryNav.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      navToggle.setAttribute("aria-expanded", "false");
      primaryNav.classList.remove("open");
    });
  });
}

generateBtn.addEventListener("click", handleGenerateQuote);

// Load persisted quote history on initial page load
document.addEventListener("DOMContentLoaded", () => {
  loadHistory();
});