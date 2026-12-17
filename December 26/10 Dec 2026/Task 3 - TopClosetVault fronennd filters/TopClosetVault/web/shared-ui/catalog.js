
// Get filter buttons
const brandButtons = document.querySelectorAll("[data-brand-filter]");
const categoryButtons = document.querySelectorAll("[data-category-filter]");
const conditionButtons = document.querySelectorAll("[data-condition-filter]");

// Get price sliders
const minSlider = document.getElementById("min-price");
const maxSlider = document.getElementById("max-price");

const minValue = document.getElementById("min-price-value");
const maxValue = document.getElementById("max-price-value");

// Get products and count
const products = document.querySelectorAll(".product-card");
const productCount = document.getElementById("product-count");

// Selected filter values
let selectedBrand = "all";
let selectedCategory = "all";
let selectedCondition = "all";

// Update selected button appearance
function updateButtons(buttons, selected, attribute) {
    buttons.forEach(button => {
        const active = button.dataset[attribute] === selected;

        button.classList.toggle("bg-brand", active);
        button.classList.toggle("text-white", active);
        button.classList.toggle("border", !active);
        button.classList.toggle("border-brand", !active);
    });
}

// Filter products
function applyFilters() {
    const minPrice = Number(minSlider.value);
    const maxPrice = Number(maxSlider.value);

    let visibleCount = 0;

    products.forEach(product => {
        const brand = product.dataset.brand;
        const category = product.dataset.category;
        const condition = product.dataset.condition;
        const price = Number(product.dataset.price);

        const matches =
            (selectedBrand === "all" || brand === selectedBrand) &&
            (selectedCategory === "all" || category === selectedCategory) &&
            (selectedCondition === "all" || condition === selectedCondition) &&
            price >= minPrice &&
            price <= maxPrice;

        product.classList.toggle("hidden", !matches);

        if (matches) visibleCount++;
    });

    productCount.textContent = visibleCount;
}

// Brand filter events
brandButtons.forEach(button => {
    button.addEventListener("click", () => {
        selectedBrand = button.dataset.brandFilter;

        updateButtons(brandButtons, selectedBrand, "brandFilter");
        applyFilters();
    });
});

// Category filter events
categoryButtons.forEach(button => {
    button.addEventListener("click", () => {
        selectedCategory = button.dataset.categoryFilter;

        updateButtons(categoryButtons, selectedCategory, "categoryFilter");
        applyFilters();
    });
});

// Condition filter events
conditionButtons.forEach(button => {
    button.addEventListener("click", () => {
        selectedCondition = button.dataset.conditionFilter;

        updateButtons(conditionButtons, selectedCondition, "conditionFilter");
        applyFilters();
    });
});

// Price slider functionality
function updatePrices(event) {
    let min = Number(minSlider.value);
    let max = Number(maxSlider.value);

    if (min > max) {
        if (event.target === minSlider) {
            maxSlider.value = min;
            max = min;
        } else {
            minSlider.value = max;
            min = max;
        }
    }

    minValue.textContent = min;
    maxValue.textContent = max;

    applyFilters();
}

minSlider.addEventListener("input", updatePrices);
maxSlider.addEventListener("input", updatePrices);

// Initial setup
updateButtons(brandButtons, selectedBrand, "brandFilter");
updateButtons(categoryButtons, selectedCategory, "categoryFilter");
updateButtons(conditionButtons, selectedCondition, "conditionFilter");

updatePrices({ target: minSlider });

// Responsive filter panel
const filterPanel = document.getElementById(
    "catalog-filter-panel"
);

if (filterPanel) {
    filterPanel.open = window.matchMedia(
        "(min-width: 1024px)"
    ).matches;
}