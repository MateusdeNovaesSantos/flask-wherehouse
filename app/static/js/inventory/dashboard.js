
document.getElementById("form-product").addEventListener("submit", async (e) => {
    e.preventDefault();
    
    const data = {
        name: document.getElementById("item-name").value,
        price: parseFloat(document.getElementById("item-price").value)
    };
    console.log("Enviando:", data);
    
    const res = await fetch("/api/products", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    });

    const json = await res.json();
    console.log("Resposta do servidor:", res.status, json);
    const div = document.getElementById("response");
    div.classList.remove("d-none");
    div.style.display = "block";
    div.innerHTML = `<pre>${JSON.stringify(json, null, 2)}</pre>`;
});