const form = document.querySelector("#search-form");

form.addEventListener("submit", async function (event) {
  event.preventDefault();

  const query = document.querySelector("#query").value;
  const response = await fetch("https://api.chucknorris.io/jokes/search?query=" + encodeURIComponent(query));
  const data = await response.json();
  const results = document.querySelector("#results");

  results.innerHTML = "";

  for (let i = 0; i < data.result.length; i++) {
    const joke = document.createElement("p");
    joke.textContent = data.result[i].value;
    results.appendChild(joke);
  }
});
