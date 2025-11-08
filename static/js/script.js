console.log("JS loaded successfully");

function testAPI() {
  console.log("Button clicked!");
  fetch("/api/incidents")
    .then(res => res.json())
    .then(data => {
      console.log("Data received:", data);
      document.getElementById("result").textContent = JSON.stringify(data, null, 2);
    })
    .catch(err => {
      console.error("Error:", err);
      document.getElementById("result").textContent = "Error: " + err;
    });
}
