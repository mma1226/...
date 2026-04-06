// ===== Product Data =====
const products = [
  // Footwear
  { name: "GEL-TEREMOA", color: "GRAPHITE GREY/TEAL", category: "footwear", price: 220, soldOut: false, img: "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&h=450&fit=crop" },
  { name: "GEL-STYRAX", color: "GRAPHITE GREY/INK TEAL", category: "footwear", price: 200, soldOut: false, img: "https://images.unsplash.com/photo-1606107557195-0e29a4b5b4aa?w=600&h=450&fit=crop" },
  { name: "GEL-STYRAX", color: "OBSIDIAN GREY/RUST ORANGE", category: "footwear", price: 200, soldOut: false, img: "https://images.unsplash.com/photo-1551107696-a4b0c5a0d9a2?w=600&h=450&fit=crop" },
  { name: "STYRAX BREEZE", color: "BLACK/BLACK", category: "footwear", price: 180, soldOut: false, img: "https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?w=600&h=450&fit=crop" },
  // Outerwear
  { name: "MIRBELIOIDS SHIRT JACKET", color: "GREY", category: "outerwear", price: 520, soldOut: false, img: "https://images.unsplash.com/photo-1591047139829-d91aecb6caea?w=600&h=450&fit=crop" },
  { name: "MIRBELIOIDS SHIRT JACKET", color: "BLACK", category: "outerwear", price: 520, soldOut: false, img: "https://images.unsplash.com/photo-1548126032-079a0fb0099d?w=600&h=450&fit=crop" },
  { name: "SATUREJA BLOUSON", color: "TEAL", category: "outerwear", price: 480, soldOut: false, img: "https://images.unsplash.com/photo-1544022613-e87ca75a784a?w=600&h=450&fit=crop" },
  { name: "SATUREJA COAT", color: "BLACK", category: "outerwear", price: 640, soldOut: false, img: "https://images.unsplash.com/photo-1539533018447-63fcce2678e3?w=600&h=450&fit=crop" },
  { name: "STYRAX TRACK JACKET", color: "MOLE", category: "outerwear", price: 380, soldOut: false, img: "https://images.unsplash.com/photo-1551488831-00ddcb6c6bd3?w=600&h=450&fit=crop" },
  { name: "STYRAX TRACK JACKET", color: "ANTHRACITE", category: "outerwear", price: 380, soldOut: false, img: "https://images.unsplash.com/photo-1591047139829-d91aecb6caea?w=600&h=450&fit=crop" },
  // Bottoms
  { name: "MIRBELIOIDS TROUSER", color: "GREY", category: "bottoms", price: 360, soldOut: false, img: "https://images.unsplash.com/photo-1624378439575-d8705ad7ae80?w=600&h=450&fit=crop" },
  { name: "MIRBELIOIDS TROUSER", color: "BLACK", category: "bottoms", price: 360, soldOut: false, img: "https://images.unsplash.com/photo-1594938298603-c8148c4dae35?w=600&h=450&fit=crop" },
  { name: "MIRBELIOIDS TROUSER", color: "TEAL", category: "bottoms", price: 360, soldOut: false, img: "https://images.unsplash.com/photo-1624378439575-d8705ad7ae80?w=600&h=450&fit=crop" },
  { name: "STYRAX TRACK PANTS", color: "MOLE", category: "bottoms", price: 290, soldOut: false, img: "https://images.unsplash.com/photo-1594938298603-c8148c4dae35?w=600&h=450&fit=crop" },
  { name: "STYRAX TRACK PANTS", color: "ANTHRACITE", category: "bottoms", price: 290, soldOut: false, img: "https://images.unsplash.com/photo-1624378439575-d8705ad7ae80?w=600&h=450&fit=crop" },
  // Knitwear
  { name: "OXALIDIC KNIT CARDIGAN", color: "MOLE", category: "knitwear", price: 420, soldOut: false, img: "https://images.unsplash.com/photo-1620799140408-edc6dcb6d633?w=600&h=450&fit=crop" },
  { name: "OXALIDIC KNIT CARDIGAN", color: "INK BLUE", category: "knitwear", price: 420, soldOut: false, img: "https://images.unsplash.com/photo-1620799140408-edc6dcb6d633?w=600&h=450&fit=crop" },
  { name: "LARICOID KNIT JUMPER", color: "MIST/RUST", category: "knitwear", price: 380, soldOut: false, img: "https://images.unsplash.com/photo-1576566588028-4147f3842f27?w=600&h=450&fit=crop" },
  { name: "LARICOID KNIT JUMPER", color: "BLUE HAZE/LEMON", category: "knitwear", price: 380, soldOut: false, img: "https://images.unsplash.com/photo-1576566588028-4147f3842f27?w=600&h=450&fit=crop" },
  { name: "LARICOID KNIT JUMPER", color: "ANCHOR GREY/SKY", category: "knitwear", price: 380, soldOut: false, img: "https://images.unsplash.com/photo-1576566588028-4147f3842f27?w=600&h=450&fit=crop" },
  // Tops
  { name: "PYROLOI SWEAT SHIRT", color: "BLACK", category: "tops", price: 280, soldOut: false, img: "https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=600&h=450&fit=crop" },
  { name: "PYROLOI SWEAT SHIRT", color: "TEAL", category: "tops", price: 280, soldOut: false, img: "https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=600&h=450&fit=crop" },
  { name: "TAMARICA SS T-SHIRT", color: "BLACK", category: "tops", price: 140, soldOut: false, img: "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=600&h=450&fit=crop" },
  { name: "TAMARICA SS T-SHIRT", color: "WHITE", category: "tops", price: 140, soldOut: false, img: "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=600&h=450&fit=crop" },
  { name: "TAMARICA SS T-SHIRT", color: "INK BLUE", category: "tops", price: 140, soldOut: false, img: "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=600&h=450&fit=crop" },
  { name: "TAMARICA LS T-SHIRT", color: "BLACK", category: "tops", price: 160, soldOut: true, img: "https://images.unsplash.com/photo-1618354691373-d851c5c3a990?w=600&h=450&fit=crop" },
  { name: "TAMARICA LS T-SHIRT", color: "WHITE", category: "tops", price: 160, soldOut: false, img: "https://images.unsplash.com/photo-1618354691373-d851c5c3a990?w=600&h=450&fit=crop" },
  { name: "TAMARICA LS T-SHIRT", color: "TEAL", category: "tops", price: 160, soldOut: false, img: "https://images.unsplash.com/photo-1618354691373-d851c5c3a990?w=600&h=450&fit=crop" },
  // Accessories
  { name: "MIRBELIOIDS CAP", color: "BLACK", category: "accessories", price: 95, soldOut: false, img: "https://images.unsplash.com/photo-1588850561407-ed78c334e67a?w=600&h=450&fit=crop" },
  { name: "MIRBELIOIDS CAP", color: "INK BLUE", category: "accessories", price: 95, soldOut: false, img: "https://images.unsplash.com/photo-1588850561407-ed78c334e67a?w=600&h=450&fit=crop" },
  { name: "MIRBELIOIDS CAP", color: "MOLE", category: "accessories", price: 95, soldOut: false, img: "https://images.unsplash.com/photo-1588850561407-ed78c334e67a?w=600&h=450&fit=crop" },
  { name: "AQUIFOLIA KNIT HAT", color: "MIST/RUST", category: "accessories", price: 120, soldOut: false, img: "https://images.unsplash.com/photo-1576871337632-b9aef4c17ab9?w=600&h=450&fit=crop" },
  { name: "AQUIFOLIA KNIT HAT", color: "ANCHOR GREY/SKY", category: "accessories", price: 120, soldOut: false, img: "https://images.unsplash.com/photo-1576871337632-b9aef4c17ab9?w=600&h=450&fit=crop" },
  { name: "AQUIFOLIA KNIT HAT", color: "BLUE HAZE/LEMON", category: "accessories", price: 120, soldOut: false, img: "https://images.unsplash.com/photo-1576871337632-b9aef4c17ab9?w=600&h=450&fit=crop" },
  { name: "AQUIFOLIA KNIT GLOVE", color: "MIST/RUST", category: "accessories", price: 110, soldOut: false, img: "https://images.unsplash.com/photo-1545170241-e489b2e69ece?w=600&h=450&fit=crop" },
  { name: "AQUIFOLIA KNIT GLOVE", color: "ANCHOR GREY/SKY", category: "accessories", price: 110, soldOut: false, img: "https://images.unsplash.com/photo-1545170241-e489b2e69ece?w=600&h=450&fit=crop" },
  { name: "AQUIFOLIA KNIT GLOVE", color: "BLUE HAZE/LEMON", category: "accessories", price: 110, soldOut: false, img: "https://images.unsplash.com/photo-1545170241-e489b2e69ece?w=600&h=450&fit=crop" },
];

// ===== State =====
let cart = [];
let selectedSize = null;
let currentProduct = null;

// ===== DOM Elements =====
const grid = document.getElementById("productGrid");
const bannerEl = document.getElementById("banner");
const bannerClose = document.getElementById("bannerClose");
const modalOverlay = document.getElementById("modalOverlay");
const modal = document.getElementById("modal");
const modalClose = document.getElementById("modalClose");
const modalImage = document.getElementById("modalImage");
const modalName = document.getElementById("modalName");
const modalPrice = document.getElementById("modalPrice");
const modalColor = document.getElementById("modalColor");
const modalSizes = document.getElementById("modalSizes");
const addToCartBtn = document.getElementById("addToCartBtn");
const cartBtn = document.getElementById("cartBtn");
const cartDrawer = document.getElementById("cartDrawer");
const cartOverlay = document.getElementById("cartOverlay");
const cartCloseBtn = document.getElementById("cartClose");
const cartItemsEl = document.getElementById("cartItems");
const cartFooter = document.getElementById("cartFooter");
const cartTotalEl = document.getElementById("cartTotal");
const filterBtns = document.querySelectorAll(".filter-btn");

// ===== Sizes per category =====
function getSizes(category) {
  if (category === "footwear") return ["38", "39", "40", "41", "42", "43", "44", "45"];
  if (category === "accessories") return ["OS"];
  return ["XS", "S", "M", "L", "XL"];
}

// ===== Render Products =====
function renderProducts(filter = "all") {
  const filtered = filter === "all" ? products : products.filter(p => p.category === filter);
  grid.innerHTML = "";
  filtered.forEach((product, i) => {
    const card = document.createElement("div");
    card.className = "product-card";
    card.style.animationDelay = `${Math.min(i * 0.04, 0.4)}s`;
    card.innerHTML = `
      <div class="product-image-wrap">
        <img class="product-img" src="${product.img}" alt="${product.name}" loading="lazy">
        ${product.soldOut ? '<span class="product-badge">Sold out</span>' : ""}
      </div>
      <div class="product-info">
        <p class="product-name">${product.name}</p>
        <p class="product-price">&pound;${product.price} &mdash; ${product.color}</p>
      </div>
    `;
    card.addEventListener("click", () => openModal(product));
    grid.appendChild(card);
  });
}

// ===== Modal =====
function openModal(product) {
  currentProduct = product;
  selectedSize = null;
  modalName.textContent = product.name;
  modalPrice.innerHTML = `&pound;${product.price}`;
  modalColor.textContent = product.color;
  modalImage.innerHTML = `<img src="${product.img}" alt="${product.name}">`;

  const sizes = getSizes(product.category);
  modalSizes.innerHTML = sizes.map(s =>
    `<button class="size-btn" data-size="${s}">${s}</button>`
  ).join("");

  modalSizes.querySelectorAll(".size-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      modalSizes.querySelectorAll(".size-btn").forEach(b => b.classList.remove("selected"));
      btn.classList.add("selected");
      selectedSize = btn.dataset.size;
    });
  });

  if (product.soldOut) {
    addToCartBtn.textContent = "Sold Out";
    addToCartBtn.classList.add("sold-out");
    addToCartBtn.disabled = true;
  } else {
    addToCartBtn.textContent = "Add to Cart";
    addToCartBtn.classList.remove("sold-out");
    addToCartBtn.disabled = false;
  }

  modalOverlay.classList.add("open");
  modal.classList.add("open");
  document.body.style.overflow = "hidden";
}

function closeModal() {
  modalOverlay.classList.remove("open");
  modal.classList.remove("open");
  document.body.style.overflow = "";
}

// ===== Cart =====
function addToCart() {
  if (!currentProduct || currentProduct.soldOut) return;
  if (!selectedSize) {
    addToCartBtn.textContent = "Select a size";
    setTimeout(() => { addToCartBtn.textContent = "Add to Cart"; }, 1200);
    return;
  }
  cart.push({
    ...currentProduct,
    size: selectedSize,
    id: Date.now()
  });
  updateCartUI();
  closeModal();
  openCart();
}

function removeFromCart(id) {
  cart = cart.filter(item => item.id !== id);
  updateCartUI();
}

function updateCartUI() {
  cartBtn.textContent = `Cart (${cart.length})`;
  if (cart.length === 0) {
    cartItemsEl.innerHTML = '<p class="cart-empty">Your cart is empty.</p>';
    cartFooter.style.display = "none";
    return;
  }
  cartFooter.style.display = "block";
  const total = cart.reduce((sum, item) => sum + item.price, 0);
  cartTotalEl.innerHTML = `&pound;${total}`;
  cartItemsEl.innerHTML = cart.map(item => `
    <div class="cart-item">
      <div class="cart-item-img"><img src="${item.img}" alt="${item.name}"></div>
      <div class="cart-item-details">
        <p class="cart-item-name">${item.name}</p>
        <p class="cart-item-meta">${item.color} &middot; Size ${item.size}</p>
        <p class="cart-item-price">&pound;${item.price}</p>
        <button class="cart-item-remove" data-id="${item.id}">Remove</button>
      </div>
    </div>
  `).join("");
  cartItemsEl.querySelectorAll(".cart-item-remove").forEach(btn => {
    btn.addEventListener("click", () => removeFromCart(Number(btn.dataset.id)));
  });
}

function openCart() {
  cartDrawer.classList.add("open");
  cartOverlay.classList.add("open");
  document.body.style.overflow = "hidden";
}

function closeCart() {
  cartDrawer.classList.remove("open");
  cartOverlay.classList.remove("open");
  document.body.style.overflow = "";
}

// ===== Event Listeners =====
bannerClose.addEventListener("click", () => bannerEl.classList.add("hidden"));

modalClose.addEventListener("click", closeModal);
modalOverlay.addEventListener("click", closeModal);

addToCartBtn.addEventListener("click", addToCart);

cartBtn.addEventListener("click", (e) => { e.preventDefault(); openCart(); });
cartCloseBtn.addEventListener("click", closeCart);
cartOverlay.addEventListener("click", closeCart);

filterBtns.forEach(btn => {
  btn.addEventListener("click", () => {
    filterBtns.forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    renderProducts(btn.dataset.filter);
  });
});

// Close on Escape
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") {
    closeModal();
    closeCart();
  }
});

// ===== Init =====
renderProducts();
