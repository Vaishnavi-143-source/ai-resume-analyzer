const form = document.querySelector("form");
const button = document.querySelector("button");
const loader = document.getElementById("loading");

form.addEventListener("submit", () => {
    button.disabled = true;
    loader.classList.remove("hidden");
});
