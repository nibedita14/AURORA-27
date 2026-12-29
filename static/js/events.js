document.addEventListener("DOMContentLoaded", function () {
    const searchInput = document.getElementById("eventSearch");
    const categoryFilter = document.getElementById("categoryFilter");
    const eventCards = document.querySelectorAll(".event-card");
    const noResults = document.getElementById("noResults");
    // Check whether all elements are connected
    if (!searchInput || !categoryFilter || !noResults) {
        console.error("AURORA: Search/filter HTML elements not found.");
        return;
    }
    function filterEvents() {
        const searchText = searchInput.value.toLowerCase().trim();
        const selectedCategory = categoryFilter.value.toLowerCase();
        let visibleCount = 0;
        eventCards.forEach(card => {
            const name = card.querySelector("h2").textContent.toLowerCase();
            const description = card.querySelector(".card-content p").textContent.toLowerCase();
            const category = card.dataset.category.toLowerCase();
            const matchesSearch =
                name.includes(searchText) ||
                description.includes(searchText);
            const matchesCategory =
                selectedCategory === "all" ||
                category === selectedCategory;
            const shouldShow = matchesSearch && matchesCategory;
            card.style.display = shouldShow ? "flex" : "none";
            if (shouldShow) {
                visibleCount++;
            }
        });
        noResults.hidden = visibleCount > 0;
    }
    searchInput.addEventListener("input", filterEvents);
    categoryFilter.addEventListener("change", filterEvents);
    console.log("AURORA: Search and filters initialized.");
});
