const form = document.getElementById("form");
const result = document.getElementById("result");

async function loadInfo() {
  const info = await (await fetch("/api/info")).json();
  for (const [name, [low, high]] of Object.entries(info.ranges))
    form.elements[name].nextElementSibling.textContent = `Training data: ${low} to ${high}`;
  document.getElementById("info").textContent =
    `Decision tree trained on a ${info.rows}-row dataset. Test accuracy: ${Math.round(info.accuracy * 100)}% on ${info.test_rows} rows.`;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  try {
    const response = await fetch("/api/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(Object.fromEntries(new FormData(form))),
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error);
    result.className = data.condition;
    result.textContent = `Panel condition: ${data.condition}` +
      (data.outside_range.length ? ". Some readings are outside the training data, so treat this with caution." : "");
  } catch (error) {
    result.className = "error";
    result.textContent = `Could not check the panel. ${error.message}`;
  }
});

form.addEventListener("input", () => { result.textContent = ""; result.className = ""; });
loadInfo();
