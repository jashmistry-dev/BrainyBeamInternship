
// Sample customer reviews
const reviews = [
    {
        quote: "An exceptional luxury shopping experience. Everything was wonderful!",
        name: "Sarah M."
    },
    {
        quote: "Beautiful designer pieces and a smooth shopping experience.",
        name: "Emily R."
    },
    {
        quote: "I loved the collection. The quality and presentation were excellent!",
        name: "Olivia K."
    }
];

// Track currently displayed review
let currentReview = 0;

// Get HTML elements
const quoteElement = document.getElementById("review-quote");
const nameElement = document.getElementById("review-name");
const counterElement = document.getElementById("review-counter");

const previousButton = document.getElementById("prev-review");
const nextButton = document.getElementById("next-review");

// Display a review
function showReview() {
    const review = reviews[currentReview];

    quoteElement.textContent = `"${review.quote}"`;
    nameElement.textContent = review.name;

    counterElement.textContent =
        `${currentReview + 1} / ${reviews.length}`;
}

// Previous review
previousButton.addEventListener("click", function () {
    currentReview =
        (currentReview - 1 + reviews.length) % reviews.length;

    showReview();
});

// Next review
nextButton.addEventListener("click", function () {
    currentReview =
        (currentReview + 1) % reviews.length;

    showReview();
});

// Display first review initially
showReview();
