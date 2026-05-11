const user = localStorage.getItem("user");

const form = document.getElementById("recommendation-form");
const loadingText = document.getElementById("loading");
const errorText = document.getElementById("error");
const logoutBtn = document.getElementById("logout-button");

if (form) {
  form.addEventListener("submit", async function (event) {
    event.preventDefault();

    loadingText.classList.remove("hidden");
    errorText.classList.add("hidden");

    const formData = {
      brand: document.getElementById("brand").value,
      budget: document.getElementById("budget").value,
      gender: document.getElementById("gender").value,
      category: document.getElementById("category").value,
      product_type: document.getElementById("product-type")
        ? document.getElementById("product-type").value
        : ""
    };

    try {
      const response = await fetch("http://127.0.0.1:5000/recommend", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(formData),
      });

      const data = await response.json();

      loadingText.classList.add("hidden");

      const results = data.results || data;
      localStorage.setItem("results", JSON.stringify(results));

      window.location.href = "results.html";

    } catch (error) {
      loadingText.classList.add("hidden");
      errorText.classList.remove("hidden");
      errorText.textContent = "Error connecting to server.";
    }
  });
}

// NAVBAR LOGIC
document.addEventListener("DOMContentLoaded", () => {
  const loginLink = document.getElementById("login-link");
  const registerLink = document.getElementById("register-link");
  const welcomeText = document.getElementById("welcome-text");

  if (user) {
    if (loginLink) loginLink.style.display = "none";
    if (registerLink) registerLink.style.display = "none";

    if (welcomeText) {
      welcomeText.style.display = "inline";
      welcomeText.textContent = `Welcome back, ${user}`;
    }

    if (logoutBtn) {
      logoutBtn.style.display = "inline";
      logoutBtn.style.cursor = "pointer";

      logoutBtn.addEventListener("click", async () => {
        await fetch("http://127.0.0.1:5000/logout", {
          method: "POST",
        });

        localStorage.removeItem("user");
        window.location.reload();
      });
    }
  }
});