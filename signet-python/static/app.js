async function loadMempool() {

    const response =
    await fetch('/api/mempool');

    const data = await response.json();

    document.getElementById('mempool').innerHTML = `

        <p>TXs: ${data.size}</p>

        <p>Uso:
        ${(data.usage / 1024 / 1024).toFixed(2)} MB</p>

        <p>Fee:
        ${data.mempoolminfee}</p>
    `;
}

async function loadBlockchain() {

    const response =
    await fetch('/api/blockchain');

    const data = await response.json();

    document.getElementById('blockchain').innerHTML = `

        <p>Chain: ${data.chain}</p>

        <p>Blocos: ${data.blocks}</p>

        <p>Difficulty: ${data.difficulty}</p>
    `;
}

async function loadLatestBlock() {

    const response =
    await fetch('/api/latestblock');

    const data = await response.json();

    document.getElementById('latestblock').innerHTML = `

        <p>Status:
        ${data.topic || 'Aguardando'}</p>

        <small>${data.hash || '-'}</small>

        <p>${data.timestamp || '-'}</p>
    `;
}

async function updateDashboard() {

    await loadMempool();

    await loadBlockchain();

    await loadLatestBlock();
}

updateDashboard();

setInterval(updateDashboard, 5000);