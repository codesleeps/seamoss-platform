const PRODUCTS = [
  { id: "250", name: "Sea Moss Gel", size: "250 g jar", price: 11.95, img: "img/label-250.png" },
  { id: "500", name: "Sea Moss Gel", size: "500 g jar", price: 20.95, img: "img/label-500.png" },
];
const STORE_KEY = "islandmoss.basket.v1";
const ORDER_EMAIL = "hello@example.com";

const money = n => "£" + n.toFixed(2);
let basket = JSON.parse(localStorage.getItem(STORE_KEY) || "{}");
const $ = s => document.querySelector(s);

function renderProducts() {
  $("#products").innerHTML = PRODUCTS.map(p => `
    <article class="card">
      <div class="thumb"><img src="${p.img}" alt="Label artwork for the ${p.size}" loading="lazy"></div>
      <div>
        <h3>${p.name}</h3>
        <p class="size">${p.size}</p>
        <p class="price">${money(p.price)}</p>
        <button class="btn" data-add="${p.id}">Add to basket</button>
      </div>
    </article>`).join("");
}

function save() { localStorage.setItem(STORE_KEY, JSON.stringify(basket)); }

function count() { return Object.values(basket).reduce((a, b) => a + b, 0); }
function total() { return PRODUCTS.reduce((sum, p) => sum + p.price * (basket[p.id] || 0), 0); }

function renderBasket() {
  const lines = PRODUCTS.filter(p => basket[p.id] > 0);
  $("#basketCount").textContent = count();
  $("#basketBody").innerHTML = lines.length ? lines.map(p => `
    <div class="line">
      <div>
        <h3>${p.name}</h3>
        <p class="meta">${p.size}</p>
        <div class="qty">
          <button data-dec="${p.id}" aria-label="Decrease quantity of ${p.size}">−</button>
          <span>${basket[p.id]}</span>
          <button data-inc="${p.id}" aria-label="Increase quantity of ${p.size}">+</button>
        </div>
      </div>
      <p class="price">${money(p.price * basket[p.id])}</p>
    </div>`).join("") : `<p class="empty">Nothing in the basket yet.</p>`;
  $("#basketTotal").textContent = money(total());
  $("#checkout").disabled = !lines.length;
}

function change(id, delta) {
  basket[id] = Math.max(0, (basket[id] || 0) + delta);
  if (!basket[id]) delete basket[id];
  save(); renderBasket();
}

function openBasket() {
  $("#basket").hidden = false;
  $("#scrim").hidden = false;
  requestAnimationFrame(() => $("#basket").dataset.open = "true");
  $("#basketClose").focus();
}
function closeBasket() {
  $("#basket").dataset.open = "false";
  $("#scrim").hidden = true;
  $("#basket").hidden = true;
  $("#basketOpen").focus();
}

document.addEventListener("click", e => {
  const add = e.target.closest("[data-add]");
  if (add) { change(add.dataset.add, 1); openBasket(); }
  const inc = e.target.closest("[data-inc]");
  if (inc) change(inc.dataset.inc, 1);
  const dec = e.target.closest("[data-dec]");
  if (dec) change(dec.dataset.dec, -1);
});
$("#basketOpen").addEventListener("click", openBasket);
$("#basketClose").addEventListener("click", closeBasket);
$("#scrim").addEventListener("click", closeBasket);
document.addEventListener("keydown", e => { if (e.key === "Escape") closeBasket(); });

$("#checkout").addEventListener("click", () => {
  const lines = PRODUCTS.filter(p => basket[p.id] > 0)
    .map(p => `${basket[p.id]} x ${p.name} ${p.size} (${money(p.price)})`);
  const body = `Order request\n\n${lines.join("\n")}\n\nTotal: ${money(total())}\n\nName:\nAddress / pickup:\n`;
  window.location.href =
    `mailto:${ORDER_EMAIL}?subject=${encodeURIComponent("Order request — Island Moss")}&body=${encodeURIComponent(body)}`;
  $("#checkoutNote").textContent =
    "No payment is taken here. This opens a pre-filled order request in your email app.";
});

renderProducts();
renderBasket();
$("#yr").textContent = new Date().getFullYear();
