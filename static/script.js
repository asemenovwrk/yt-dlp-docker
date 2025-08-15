document.addEventListener('DOMContentLoaded', function() {
    const urlInput = document.getElementById('url-input');
    const downloadBtn = document.getElementById('download-btn');
    const statusMessage = document.getElementById('status-message');

    downloadBtn.addEventListener('click', handleDownload);
    urlInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            handleDownload();
        }
    });

    async function handleDownload() {
        const url = urlInput.value.trim();
        
        if (!url) {
            showMessage('Please enter a YouTube URL', 'error');
            return;
        }

        downloadBtn.disabled = true;
        showMessage('Downloading video... Please wait...', 'loading');

        try {
            const response = await fetch('/download', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ url: url })
            });

            const data = await response.json();

            if (response.ok) {
                showMessage(data.message, 'success');
                urlInput.value = '';
            } else {
                showMessage(data.message || 'Download failed', 'error');
            }
        } catch (error) {
            showMessage('Network error: ' + error.message, 'error');
        } finally {
            downloadBtn.disabled = false;
        }
    }

    function showMessage(message, type) {
        statusMessage.textContent = message;
        statusMessage.className = 'status-message ' + type;
        
        if (type !== 'loading') {
            setTimeout(() => {
                statusMessage.style.display = 'none';
            }, 5000);
        }
    }
});