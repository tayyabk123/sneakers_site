const form = document.getElementById("recommendation-form");
const loadingText = document.getElementById("loading");
const errorText = document.getElementById("error");

form.addEventListener("submit", async function (event) {
  event.preventDefault();

  // shows the loading text and hises the error text
  loadingText.classList.remove("hidden");
  errorText.classList.add("hidden");
  errorText.textContent = "";

  // collect the data from form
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

    // hides loading text
    loadingText.classList.add("hidden");

    // backend messages like nothing found
    if (data.message) {
      localStorage.setItem("message", data.message);
    }

    // properyly save results
    const results = data.results || data;
    localStorage.setItem("results", JSON.stringify(results));

    // goes to results page
    window.location.href = "results.html";

  } catch (error) {
    loadingText.classList.add("hidden");
    errorText.classList.remove("hidden");
    errorText.textContent = "Error connecting to server.";
    console.error(error);
  }
});
