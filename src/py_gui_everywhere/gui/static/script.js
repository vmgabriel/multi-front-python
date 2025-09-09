document.getElementById("test-btn").addEventListener("click", () => {
  fetch("/api/hello")
    .then(res => res.json())
    .then(data => alert(data.message));
});