async function register() {
    const username = document.getElementById("username").value;
    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;
  
    const response = await fetch("http://127.0.0.1:5000/register", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        username: username,
        email: email,
        password: password,
      }),
    });
  
    const data = await response.json();
  
    if (response.ok) {
      alert("Registration successful");
      window.location.href = "login.html";
    } else {
      document.getElementById("error").innerText = data.error;
    }
  }