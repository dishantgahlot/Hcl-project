const MONTHLY_DATA = [
  { month: "2014-01", sales: 14236.895, profit: 2450.1907, orders: 32 },
  { month: "2014-02", sales: 4519.892, profit: 862.3084, orders: 28 },
  { month: "2014-03", sales: 55691.009, profit: 498.7299, orders: 71 },
  { month: "2014-04", sales: 28295.345, profit: 3488.8352, orders: 66 },
  { month: "2014-05", sales: 23648.287, profit: 2738.7096, orders: 69 },
  { month: "2014-06", sales: 34595.1276, profit: 4976.5244, orders: 66 },
  { month: "2014-07", sales: 33946.393, profit: -841.4826, orders: 65 },
  { month: "2014-08", sales: 27909.4685, profit: 5318.105, orders: 72 },
  { month: "2014-09", sales: 81777.3508, profit: 8328.0994, orders: 130 },
  { month: "2014-10", sales: 31453.393, profit: 3448.2573, orders: 78 },
  { month: "2014-11", sales: 78628.7167, profit: 9292.1269, orders: 151 },
  { month: "2014-12", sales: 69545.6205, profit: 8983.5699, orders: 141 },
  { month: "2015-01", sales: 18174.0756, profit: -3281.007, orders: 29 },
  { month: "2015-02", sales: 11951.411, profit: 2813.8508, orders: 36 },
  { month: "2015-03", sales: 38726.252, profit: 9732.0978, orders: 79 },
  { month: "2015-04", sales: 34195.2085, profit: 4187.4962, orders: 72 },
  { month: "2015-05", sales: 30131.6865, profit: 4667.869, orders: 74 },
  { month: "2015-06", sales: 24797.292, profit: 3335.5572, orders: 68 },
  { month: "2015-07", sales: 28765.325, profit: 3288.6483, orders: 66 },
  { month: "2015-08", sales: 36898.3322, profit: 5355.8084, orders: 68 },
  { month: "2015-09", sales: 64595.918, profit: 8209.1627, orders: 140 },
  { month: "2015-10", sales: 31404.9235, profit: 2817.366, orders: 87 },
  { month: "2015-11", sales: 75972.5635, profit: 12474.7884, orders: 158 },
  { month: "2015-12", sales: 74919.5212, profit: 8016.9659, orders: 161 },
  { month: "2016-01", sales: 18542.491, profit: 2824.8233, orders: 48 },
  { month: "2016-02", sales: 22978.815, profit: 5004.5795, orders: 45 },
  { month: "2016-03", sales: 51715.875, profit: 3611.968, orders: 86 },
  { month: "2016-04", sales: 38750.039, profit: 2977.8149, orders: 89 },
  { month: "2016-05", sales: 56987.728, profit: 8662.1464, orders: 108 },
  { month: "2016-06", sales: 40344.534, profit: 4750.3781, orders: 97 },
  { month: "2016-07", sales: 39261.963, profit: 4432.8779, orders: 96 },
  { month: "2016-08", sales: 31115.3743, profit: 2062.0693, orders: 90 },
  { month: "2016-09", sales: 73410.0249, profit: 9328.6576, orders: 192 },
  { month: "2016-10", sales: 59687.745, profit: 16243.1425, orders: 105 },
  { month: "2016-11", sales: 79411.9658, profit: 4011.4075, orders: 183 },
  { month: "2016-12", sales: 96999.043, profit: 17885.3093, orders: 176 },
  { month: "2017-01", sales: 43971.374, profit: 7140.4391, orders: 69 },
  { month: "2017-02", sales: 20301.1334, profit: 1613.872, orders: 53 },
  { month: "2017-03", sales: 58872.3528, profit: 14751.8915, orders: 118 },
  { month: "2017-04", sales: 36521.5361, profit: 933.29, orders: 116 },
  { month: "2017-05", sales: 44261.1102, profit: 6342.5828, orders: 118 },
  { month: "2017-06", sales: 52981.7257, profit: 8223.3357, orders: 133 },
  { month: "2017-07", sales: 45264.416, profit: 6952.6212, orders: 111 },
  { month: "2017-08", sales: 63120.888, profit: 9040.9557, orders: 111 },
  { month: "2017-09", sales: 87866.652, profit: 10991.5556, orders: 226 },
  { month: "2017-10", sales: 77776.9232, profit: 9275.2755, orders: 147 },
  { month: "2017-11", sales: 118447.825, profit: 9690.1037, orders: 261 },
  { month: "2017-12", sales: 83829.3188, profit: 8483.3468, orders: 224 }
];

const REGION_DATA = [
  { region: "West", sales: 725457.8245, profit: 108418.4489, orders: 1611 },
  { region: "East", sales: 678781.24, profit: 91522.78, orders: 1401 },
  { region: "Central", sales: 501239.8908, profit: 39706.3625, orders: 1175 },
  { region: "South", sales: 391721.905, profit: 46749.4303, orders: 822 }
];

const CATEGORY_DATA = [
  { category: "Technology", sales: 836154.033, profit: 145454.9481, quantity: 6939, color: "#0078d4" },
  { category: "Furniture", sales: 741999.7953, profit: 18451.2728, quantity: 8028, color: "#12239e" },
  { category: "Office Supplies", sales: 719047.032, profit: 122490.8008, quantity: 22906, color: "#e66c37" }
];

const TOP_PRODUCTS = [
  { name: "Canon imageCLASS 2200 Advanced Copier", category: "Technology", subCategory: "Copiers", sales: 61599.824, profit: 25199.928, quantity: 20 },
  { name: "Fellowes PB500 Electric Punch Plastic Comb Binding Machine with Manual Bind", category: "Office Supplies", subCategory: "Binders", sales: 27453.384, profit: 7753.039, quantity: 31 },
  { name: "Cisco TelePresence System EX90 Videoconferencing Unit", category: "Technology", subCategory: "Machines", sales: 22638.48, profit: -1811.0784, quantity: 6 },
  { name: "HON 5400 Series Task Chairs for Big and Tall", category: "Furniture", subCategory: "Chairs", sales: 21870.576, profit: 0.0, quantity: 39 },
  { name: "GBC DocuBind TL300 Electric Binding System", category: "Office Supplies", subCategory: "Binders", sales: 19823.479, profit: 2233.5051, quantity: 37 },
  { name: "GBC Ibimaster 500 Manual ProClick Binding System", category: "Office Supplies", subCategory: "Binders", sales: 19024.5, profit: 760.98, quantity: 48 },
  { name: "Hewlett Packard LaserJet 3310 Copier", category: "Technology", subCategory: "Copiers", sales: 18839.686, profit: 6983.8836, quantity: 38 },
  { name: 'HP Designjet T520 Inkjet Large Format Printer - 24" Color', category: "Technology", subCategory: "Machines", sales: 18374.895, profit: 4094.9766, quantity: 12 },
  { name: "GBC DocuBind P400 Electric Binding System", category: "Office Supplies", subCategory: "Binders", sales: 17965.068, profit: -1878.1662, quantity: 27 },
  { name: "High Speed Automatic Electric Letter Opener", category: "Office Supplies", subCategory: "Supplies", sales: 17030.312, profit: -262.0048, quantity: 11 }
];

const fmtCompact = (val) => {
  if (Math.abs(val) >= 1e6) return `$${(val / 1e6).toFixed(2)}M`;
  if (Math.abs(val) >= 1e3) return `$${(val / 1e3).toFixed(2)}K`;
  return `$${val.toFixed(2)}`;
};

const fmtCurrency = (val) =>
  new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" }).format(val);

function switchView(viewName) {
  document.querySelectorAll(".view").forEach((el) => el.classList.remove("active"));
  document.querySelectorAll(".tab-btn").forEach((el) => el.classList.remove("active"));
  document.getElementById(`view-${viewName}`).classList.add("active");
  document.querySelector(`.tab-btn[data-view="${viewName}"]`).classList.add("active");
  document.getElementById("page-title").textContent =
    viewName === "overview" ? "SALES OVERVIEW" : "PRODUCT PERFORMANCE DETAIL";
}

function renderTrendChart(yearFilter, mode) {
  const container = document.getElementById("trend-chart");
  const subtitle = document.getElementById("trend-subtitle");
  const filtered = yearFilter === "all"
    ? MONTHLY_DATA
    : MONTHLY_DATA.filter((d) => d.month.startsWith(yearFilter));

  let points = [];
  if (mode === "yearly" && yearFilter === "all") {
    subtitle.textContent = "by Year";
    const byYear = {};
    filtered.forEach((d) => {
      const y = d.month.slice(0, 4);
      byYear[y] = (byYear[y] || 0) + d.sales;
    });
    points = Object.keys(byYear).sort().map((y) => ({ label: y, value: byYear[y] }));
  } else {
    subtitle.textContent = yearFilter === "all" ? "by Month (2014–2017)" : `by Month (${yearFilter})`;
    points = filtered.map((d) => ({ label: d.month, value: d.sales }));
  }

  const w = 520;
  const h = 320;
  const pad = { top: 20, right: 20, bottom: 38, left: 58 };
  const innerW = w - pad.left - pad.right;
  const innerH = h - pad.top - pad.bottom;

  const vals = points.map((p) => p.value);
  const minVal = Math.min(...vals) * 0.9;
  const maxVal = Math.max(...vals) * 1.05;

  const xPos = (i) =>
    points.length === 1 ? pad.left + innerW / 2 : pad.left + (i / (points.length - 1)) * innerW;
  const yPos = (v) => pad.top + innerH - ((v - minVal) / (maxVal - minVal || 1)) * innerH;

  const poly = points.map((p, i) => `${xPos(i).toFixed(1)},${yPos(p.value).toFixed(1)}`).join(" ");
  const gridLines = [0, 0.25, 0.5, 0.75, 1]
    .map((t) => {
      const v = minVal + t * (maxVal - minVal);
      const y = yPos(v);
      return `
        <line x1="${pad.left}" y1="${y}" x2="${w - pad.right}" y2="${y}" stroke="#e2e8f0" stroke-dasharray="3,3" />
        <text x="${pad.left - 8}" y="${y + 4}" text-anchor="end" font-size="11" fill="#64748b">${fmtCompact(v).replace("$", "")}</text>
      `;
    })
    .join("");

  const labelStep = Math.max(1, Math.floor(points.length / 6));
  const xLabels = points
    .map((p, i) =>
      i % labelStep === 0 || i === points.length - 1
        ? `<text x="${xPos(i)}" y="${h - 10}" text-anchor="middle" font-size="11" fill="#64748b">${p.label}</text>`
        : ""
    )
    .join("");

  const dots = points
    .map(
      (p, i) =>
        `<circle cx="${xPos(i)}" cy="${yPos(p.value)}" r="${points.length <= 12 ? 4 : 2.5}" fill="#0078d4"><title>${p.label}: ${fmtCurrency(p.value)}</title></circle>`
    )
    .join("");

  container.innerHTML = `
    <svg viewBox="0 0 ${w} ${h}" width="100%" height="100%" role="img" aria-label="Sales Trend Line Chart">
      ${gridLines}
      <polyline fill="none" stroke="#0078d4" stroke-width="2.5" points="${poly}" />
      ${dots}
      ${xLabels}
    </svg>
  `;
}

function renderProductsChart(categoryFilter) {
  const container = document.getElementById("top-products-chart");
  const list = categoryFilter === "all"
    ? TOP_PRODUCTS
    : TOP_PRODUCTS.filter((p) => p.category === categoryFilter);
  const maxSales = Math.max(...list.map((p) => p.sales), 1);

  container.innerHTML = list
    .map(
      (p) => `
      <div class="bar-row" data-product="${p.name.replace(/"/g, "&quot;")}" title="${p.name}: ${fmtCurrency(p.sales)}">
        <span class="bar-name">${p.name}</span>
        <div class="bar-track"><div class="bar-fill" style="width:${(p.sales / maxSales) * 100}%"></div></div>
        <span class="bar-val">${fmtCompact(p.sales)}</span>
      </div>
    `
    )
    .join("");

  container.querySelectorAll(".bar-row").forEach((row) => {
    row.addEventListener("click", () => {
      const name = row.getAttribute("data-product");
      selectProductDetail(name);
      switchView("detail");
    });
  });
}

function renderCategoryDonut(categoryFilter) {
  const container = document.getElementById("category-chart");
  const total = CATEGORY_DATA.reduce((s, c) => s + c.sales, 0);
  const r = 56;
  const c = 2 * Math.PI * r;
  let offset = 0;

  const segments = CATEGORY_DATA.map((item) => {
    const frac = item.sales / total;
    const dash = frac * c;
    const opacity = categoryFilter === "all" || categoryFilter === item.category ? 1 : 0.25;
    const seg = `<circle cx="80" cy="80" r="${r}" fill="transparent" stroke="${item.color}" stroke-width="22"
      stroke-dasharray="${dash} ${c - dash}" stroke-dashoffset="${-offset}" opacity="${opacity}">
      <title>${item.category}: ${fmtCurrency(item.sales)} (${(frac * 100).toFixed(2)}%)</title>
    </circle>`;
    offset += dash;
    return seg;
  }).join("");

  const centerVal =
    categoryFilter === "all"
      ? fmtCompact(total)
      : fmtCompact(CATEGORY_DATA.find((x) => x.category === categoryFilter)?.sales || total);

  const legend = CATEGORY_DATA.map((item) => {
    const pct = ((item.sales / total) * 100).toFixed(1);
    return `<div class="legend-item"><span class="legend-dot" style="background:${item.color}"></span><span>${item.category} (${pct}%)</span></div>`;
  }).join("");

  container.innerHTML = `
    <svg width="160" height="160" viewBox="0 0 160 160" role="img" aria-label="Sales by Category Donut Chart">
      <g transform="rotate(-90 80 80)">${segments}</g>
      <text x="80" y="85" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">${centerVal}</text>
    </svg>
    <div class="donut-legend">${legend}</div>
  `;
}

function renderRegionChart() {
  const container = document.getElementById("region-chart");
  const maxSales = Math.max(...REGION_DATA.map((r) => r.sales));
  container.innerHTML = REGION_DATA.map(
    (r) => `
    <div class="bar-row compact" title="${r.region}: ${fmtCurrency(r.sales)}">
      <span class="bar-name">${r.region}</span>
      <div class="bar-track"><div class="bar-fill" style="width:${(r.sales / maxSales) * 100}%"></div></div>
      <span class="bar-val">${fmtCompact(r.sales)}</span>
    </div>
  `
  ).join("");
}

function updateOverviewKPIs(yearFilter, categoryFilter) {
  if (yearFilter === "all" && categoryFilter === "all") {
    document.getElementById("kpi-orders").textContent = "5,009";
    document.getElementById("kpi-aov").textContent = "$458.61";
    document.getElementById("kpi-sales").textContent = "$2.30M";
    document.getElementById("kpi-profit").textContent = "$286.40K";
    document.getElementById("kpi-units").textContent = "37,873";
    document.getElementById("kpi-margin").textContent = "12.47%";
    return;
  }

  if (yearFilter !== "all" && categoryFilter === "all") {
    const rows = MONTHLY_DATA.filter((d) => d.month.startsWith(yearFilter));
    const sales = rows.reduce((s, r) => s + r.sales, 0);
    const profit = rows.reduce((s, r) => s + r.profit, 0);
    const orders = rows.reduce((s, r) => s + r.orders, 0);
    document.getElementById("kpi-orders").textContent = orders.toLocaleString();
    document.getElementById("kpi-aov").textContent = fmtCurrency(sales / orders);
    document.getElementById("kpi-sales").textContent = fmtCompact(sales);
    document.getElementById("kpi-profit").textContent = fmtCompact(profit);
    document.getElementById("kpi-units").textContent = "—";
    document.getElementById("kpi-margin").textContent = `${((profit / sales) * 100).toFixed(2)}%`;
    return;
  }

  const cat = CATEGORY_DATA.find((c) => c.category === categoryFilter);
  if (cat) {
    document.getElementById("kpi-orders").textContent = "—";
    document.getElementById("kpi-aov").textContent = "—";
    document.getElementById("kpi-sales").textContent = fmtCompact(cat.sales);
    document.getElementById("kpi-profit").textContent = fmtCompact(cat.profit);
    document.getElementById("kpi-units").textContent = cat.quantity.toLocaleString();
    document.getElementById("kpi-margin").textContent = `${((cat.profit / cat.sales) * 100).toFixed(2)}%`;
  }
}

function selectProductDetail(productName) {
  const prod = TOP_PRODUCTS.find((p) => p.name === productName) || TOP_PRODUCTS[0];
  document.getElementById("product-select").value = prod.name;
  document.getElementById("detail-category").textContent = prod.category;
  document.getElementById("detail-subcategory").textContent = prod.subCategory;
  document.getElementById("detail-sales").textContent = fmtCompact(prod.sales);
  document.getElementById("detail-profit").textContent = fmtCompact(prod.profit);
  const margin = prod.sales ? (prod.profit / prod.sales) * 100 : 0;
  document.getElementById("detail-margin").textContent = `${margin.toFixed(2)}%`;

  document.getElementById("detail-table-body").innerHTML = `
    <tr>
      <td>${prod.sales.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</td>
      <td>${prod.category}</td>
      <td>${prod.subCategory}</td>
      <td>${prod.name}</td>
      <td>${prod.quantity}</td>
    </tr>
  `;
  document.getElementById("detail-table-total").textContent = `Total: ${fmtCurrency(prod.sales)}`;
}

function init() {
  document.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => switchView(btn.dataset.view));
  });
  document.getElementById("back-to-overview").addEventListener("click", () => switchView("overview"));

  const productSelect = document.getElementById("product-select");
  TOP_PRODUCTS.forEach((p) => {
    const opt = document.createElement("option");
    opt.value = p.name;
    opt.textContent = p.name;
    productSelect.appendChild(opt);
  });
  productSelect.addEventListener("change", (e) => selectProductDetail(e.target.value));

  const yearEl = document.getElementById("year-filter");
  const catEl = document.getElementById("category-filter");
  const modeEl = document.getElementById("trend-mode");

  const refresh = () => {
    const y = yearEl.value;
    const c = catEl.value;
    const m = modeEl.value;
    updateOverviewKPIs(y, c);
    renderTrendChart(y, m);
    renderProductsChart(c);
    renderCategoryDonut(c);
  };

  yearEl.addEventListener("change", refresh);
  catEl.addEventListener("change", refresh);
  modeEl.addEventListener("change", refresh);

  renderRegionChart();
  refresh();
  selectProductDetail(TOP_PRODUCTS[0].name);
}

document.addEventListener("DOMContentLoaded", init);
