const $ = (id) => document.getElementById(id);
let currentPage = 1;
let latestRequest = 0;

function showMessage(text, isError = false) {
  $("message").textContent = text;
  $("message").className = isError ? "error" : "";
}

// textContent keeps user input from being run as HTML
function makeElement(tag, text) {
  const element = document.createElement(tag);
  element.textContent = text;
  return element;
}

async function callApi(url, options) {
  const response = await fetch(url, options);
  const data = await response.json();
  if (!response.ok) throw new Error(data.error);
  return data;
}

async function loadItems(page = 1) {
  const requestNumber = ++latestRequest;
  const query = new URLSearchParams({ page, search: $("search").value, type: $("type").value, genre: $("genre").value });
  try {
    const data = await callApi(`/api/items?${query}`);
    if (requestNumber !== latestRequest) return; // ignore out-of-date replies
    currentPage = data.page;
    $("items").replaceChildren(...data.items.map((item) => {
      const card = document.createElement("article");
      card.className = item.item_type;
      card.append(makeElement("h3", item.title),
        makeElement("p", `${item.item_type === "movie" ? "Movie" : "Book"} · ${item.genre}`),
        makeElement("p", `Rating: ${item.rating.toFixed(1)} / 10`));
      return card;
    }));
    if (!data.items.length) $("items").append(makeElement("p", "No matching items."));
    $("count").textContent = `${data.total} item(s)`;
    $("page-info").textContent = `Page ${data.page} of ${data.pages}`;
    $("prev").disabled = data.page <= 1;
    $("next").disabled = data.page >= data.pages;
    const selected = $("genre").value;
    $("genre").replaceChildren(new Option("All genres", ""), ...data.genres.map((g) => new Option(g, g)));
    $("genre").value = selected;
  } catch (error) {
    showMessage(error.message, true);
  }
}

$("add-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const form = event.target;
  try {
    await callApi("/api/items", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(Object.fromEntries(new FormData(form))),
    });
    form.reset();
    showMessage("Item saved.");
    loadItems();
  } catch (error) {
    showMessage(error.message, true);
  }
});

$("search").addEventListener("input", () => loadItems());
$("type").addEventListener("change", () => loadItems());
$("genre").addEventListener("change", () => loadItems());
$("prev").addEventListener("click", () => loadItems(currentPage - 1));
$("next").addEventListener("click", () => loadItems(currentPage + 1));
loadItems();
