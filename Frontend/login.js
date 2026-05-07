async function login() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;
  
    const response = await fetch("http://127.0.0.1:5000/login", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        username: username,
        password: password,
      }),
    });
  
    const data = await response.json();
  
    if (response.ok) {
      window.location.href = "index.html";
    } else {
      document.getElementById("error").innerText = data.error;
    }
  }