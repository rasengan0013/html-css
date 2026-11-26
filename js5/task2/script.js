const form = document.querySelector("#search-form");

form.addEventListener("submit", async function (event) {
  event.preventDefault();

  const query = document.querySelector("#query").value;
  const response = await fetch("https://api.tvmaze.com/search/shows?q=" + encodeURIComponent(query));
  const shows = await response.json();

  console.log(shows);
});
