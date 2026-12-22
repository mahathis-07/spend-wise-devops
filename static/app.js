const COLORS = ["#7b5cff", "#2ee6a8", "#ffb84d", "#ff7b93", "#4dc3ff", "#c3a6ff"];
let chart;

async function getJson(url, options) {
  const response = await fetch(url, options);
  return response.status === 204 ? null : response.json();
}

function money(value) {
  return "₹" + Number(value).toLocaleString("en-IN");
}

function renderTable(expenses) {
  const rows = document.getElementById("rows");
  rows.innerHTML = "";
  expenses.forEach((expense) => {
    const row = document.createElement("tr");
    [expense.title, expense.category, money(expense.amount)].forEach((text) => {
      const cell = document.createElement("td");
      cell.textContent = text;
      row.appendChild(cell);
    });
    const button = document.createElement("button");
    button.textContent = "Delete";
    button.className = "delete";
    button.onclick = async () => {
      await getJson("/expenses/" + expense.id, { method: "DELETE" });
      refresh();
    };
    const cell = document.createElement("td");
    cell.appendChild(button);
    row.appendChild(cell);
    rows.appendChild(row);
  });
}

function renderChart(byCategory) {
  const labels = Object.keys(byCategory);
  document.getElementById("chart-empty").style.display = labels.length ? "none" : "block";
  if (chart) chart.destroy();
  chart = new Chart(document.getElementById("chart"), {
    type: "doughnut",
    data: { labels, datasets: [{ data: Object.values(byCategory), backgroundColor: COLORS, borderWidth: 0 }] },
    options: { plugins: { legend: { labels: { color: "#eef0ff" } } }, cutout: "65%" },
  });
}

function renderBudget(budget) {
  const fill = document.getElementById("bar-fill");
  if (budget.status === "not set") {
    document.getElementById("remaining").textContent = "—";
    document.getElementById("budget-hint").textContent = "No budget set";
    fill.style.width = "0";
    return;
  }
  const colors = { ok: "#2ee6a8", warning: "#ffb84d", over: "#ff5a78" };
  document.getElementById("remaining").textContent = money(budget.remaining);
  document.getElementById("budget-hint").textContent =
    `${budget.percent_used}% of ${money(budget.limit)} used`;
  fill.style.width = Math.min(budget.percent_used, 100) + "%";
  fill.style.background = colors[budget.status];
}

async function refresh() {
  const [expenses, summary, budget] = await Promise.all([
    getJson("/expenses"), getJson("/summary"), getJson("/budget"),
  ]);
  document.getElementById("total").textContent = money(summary.total);
  document.getElementById("count").textContent = summary.count;
  renderTable(expenses);
  renderChart(summary.by_category);
  renderBudget(budget);
}

document.getElementById("expense-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  await getJson("/expenses", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      title: document.getElementById("title").value,
      amount: parseFloat(document.getElementById("amount").value),
      category: document.getElementById("category").value,
    }),
  });
  event.target.reset();
  refresh();
});

document.getElementById("budget-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  await getJson("/budget", {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ limit: parseFloat(document.getElementById("limit").value) }),
  });
  event.target.reset();
  refresh();
});

getJson("/health").then((health) => {
  document.getElementById("build").textContent =
    health.version === "dev" ? "Build: local dev" : `Build #${health.version} • deployed by Jenkins`;
});

refresh();
