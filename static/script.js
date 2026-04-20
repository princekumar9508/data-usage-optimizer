document.addEventListener('DOMContentLoaded', () => {
    loadWishlist();
});

async function loadWishlist() {
    const response = await fetch('/api/wishlist');
    const wishlist = await response.json();
    const listElement = document.getElementById('wishlistItems');
    listElement.innerHTML = '';

    wishlist.forEach((item, index) => {
        const li = document.createElement('li');
        li.className = 'wishlist-item';
        li.innerHTML = `
            <div class="item-info">
                <div class="url">${item.url}</div>
                <span class="status ${item.status}">${item.status}</span>
            </div>
            <div class="actions">
                <span class="schedule-toggle" onclick="toggleSchedule(${index})">
                    ${item.scheduled ? '⏰' : '⚪'}
                </span>
            </div>
        `;
        listElement.appendChild(li);
    });
}

async function addToWishlist() {
    const urlInput = document.getElementById('urlInput');
    const url = urlInput.value;
    if (!url) return;

    await fetch('/api/wishlist', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ url })
    });

    urlInput.value = '';
    loadWishlist();
}

async function toggleSchedule(index) {
    await fetch('/api/schedule', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ index })
    });
    loadWishlist();
}

async function startInstantDownload() {
    const response = await fetch('/api/download/instant', { method: 'POST' });
    const result = await response.json();
    alert(result.message);
    
    // Refresh status every 2 seconds during download
    const interval = setInterval(async () => {
        await loadWishlist();
        const wishlist = await (await fetch('/api/wishlist')).json();
        const downloading = wishlist.some(item => item.status === 'downloading');
        if (!downloading) clearInterval(interval);
    }, 2000);
}
