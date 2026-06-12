document.addEventListener('DOMContentLoaded', () => {
    const audioPlayer = document.getElementById('audio-player');
    const playBtn = document.getElementById('btn-play');
    const prevBtn = document.getElementById('btn-prev');
    const nextBtn = document.getElementById('btn-next');
    
    const progressBarWrapper = document.getElementById('progress-wrapper');
    const progressBar = document.getElementById('progress-bar');
    const timeCurrent = document.getElementById('time-current');
    const timeTotal = document.getElementById('time-total');
    
    const volumeWrapper = document.getElementById('volume-wrapper');
    const volumeBar = document.getElementById('volume-bar');
    const volumeIcon = document.getElementById('volume-icon');
    
    const currentTitle = document.getElementById('current-title');
    const currentArtist = document.getElementById('current-artist');
    const songGrid = document.getElementById('song-grid');
    const queueListUI = document.getElementById('queue-list');
    
    const searchInput = document.getElementById('search-input');

    let songs = [];
    let queue = [];
    let history = [];
    let currentSong = null;
    let isPlaying = false;

    // Ambil daftar lagu dari backend Flask
    fetch('/api/songs')
        .then(response => response.json())
        .then(data => {
            songs = data;
            renderSongs(songs);
        })
        .catch(error => console.error("Error fetching songs:", error));

    function formatTime(seconds) {
        if (isNaN(seconds)) return "0:00";
        const min = Math.floor(seconds / 60);
        const sec = Math.floor(seconds % 60);
        return `${min}:${sec < 10 ? '0' : ''}${sec}`;
    }

    function renderSongs(songList) {
        songGrid.innerHTML = '';
        songList.forEach((song) => {
            const card = document.createElement('div');
            card.className = 'song-card';
            card.innerHTML = `
                <div class="song-cover">
                    <i class="fa-solid fa-music"></i>
                </div>
                <h4>${song.title}</h4>
                <p>${song.artist}</p>
                <button class="queue-add-btn" title="Tambahkan ke antrian" data-id="${song.id}">
                    <i class="fa-solid fa-plus"></i>
                </button>
                <button class="play-hover-btn" title="Putar sekarang" data-id="${song.id}">
                    <i class="fa-solid fa-play"></i>
                </button>
            `;
            songGrid.appendChild(card);
        });

        // Event listeners untuk tombol play
        document.querySelectorAll('.play-hover-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.stopPropagation();
                const songId = e.currentTarget.getAttribute('data-id');
                const song = songs.find(s => s.id === songId);
                playSong(song);
            });
        });

        // Event listeners untuk tombol tambah antrian
        document.querySelectorAll('.queue-add-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.stopPropagation();
                const songId = e.currentTarget.getAttribute('data-id');
                const song = songs.find(s => s.id === songId);
                addToQueue(song);
            });
        });
    }

    function renderQueue() {
        queueListUI.innerHTML = '';
        if (queue.length === 0) {
            queueListUI.innerHTML = '<li class="empty-queue">Antrian kosong</li>';
            return;
        }
        queue.forEach((song, index) => {
            const li = document.createElement('li');
            li.innerHTML = `<b>${index + 1}.</b> ${song.title}`;
            li.addEventListener('click', () => {
                // Hapus lagu dari antrian dan putar
                queue.splice(index, 1);
                playSong(song);
                renderQueue();
            });
            queueListUI.appendChild(li);
        });
    }

    function addToQueue(song) {
        queue.push(song);
        renderQueue();
        
        // Animasi kecil pada antrian
        queueListUI.style.transform = 'scale(1.02)';
        setTimeout(() => queueListUI.style.transform = 'scale(1)', 200);
    }

    function playSong(song) {
        if (!song) return;
        
        if (currentSong) {
            history.push(currentSong);
        }

        currentSong = song;
        audioPlayer.src = `/audio/${song.file}`;
        audioPlayer.play();
        
        isPlaying = true;
        updatePlayButton();
        
        currentTitle.textContent = song.title;
        currentArtist.textContent = song.artist;
    }

    function togglePlay() {
        if (!currentSong) {
            // Putar lagu pertama jika belum ada
            if (songs.length > 0) playSong(songs[0]);
            return;
        }

        if (isPlaying) {
            audioPlayer.pause();
        } else {
            audioPlayer.play();
        }
        isPlaying = !isPlaying;
        updatePlayButton();
    }

    function updatePlayButton() {
        if (isPlaying) {
            playBtn.innerHTML = '<i class="fa-solid fa-circle-pause"></i>';
        } else {
            playBtn.innerHTML = '<i class="fa-solid fa-circle-play"></i>';
        }
    }

    function playNext() {
        if (queue.length > 0) {
            const nextSong = queue.shift();
            renderQueue();
            playSong(nextSong);
        } else {
            // Putar lagu acak atau lagu selanjutnya dalam daftar
            const currentIndex = songs.findIndex(s => s.id === (currentSong ? currentSong.id : ''));
            const nextIndex = (currentIndex + 1) % songs.length;
            playSong(songs[nextIndex]);
        }
    }

    function playPrev() {
        if (audioPlayer.currentTime > 3) {
            // Jika sudah jalan lebih dari 3 detik, restart lagu
            audioPlayer.currentTime = 0;
        } else if (history.length > 0) {
            const prevSong = history.pop();
            // Supaya tidak masuk history dua kali
            const tempCurrent = currentSong;
            currentSong = prevSong;
            audioPlayer.src = `/audio/${prevSong.file}`;
            audioPlayer.play();
            isPlaying = true;
            updatePlayButton();
            currentTitle.textContent = prevSong.title;
            currentArtist.textContent = prevSong.artist;
            // Kembalikan lagu yang saat ini ke antrian teratas
            if (tempCurrent) {
                queue.unshift(tempCurrent);
                renderQueue();
            }
        }
    }

    // Audio Player Events
    audioPlayer.addEventListener('timeupdate', () => {
        const current = audioPlayer.currentTime;
        const duration = audioPlayer.duration;
        
        timeCurrent.textContent = formatTime(current);
        if (duration) {
            timeTotal.textContent = formatTime(duration);
            const progressPercent = (current / duration) * 100;
            progressBar.style.width = `${progressPercent}%`;
        }
    });

    audioPlayer.addEventListener('ended', playNext);

    // Progress bar click
    progressBarWrapper.addEventListener('click', (e) => {
        if (!audioPlayer.duration) return;
        const width = progressBarWrapper.clientWidth;
        const clickX = e.offsetX;
        const duration = audioPlayer.duration;
        audioPlayer.currentTime = (clickX / width) * duration;
    });

    // Volume controls
    volumeWrapper.addEventListener('click', (e) => {
        const width = volumeWrapper.clientWidth;
        const clickX = e.offsetX;
        const volume = Math.max(0, Math.min(1, clickX / width));
        audioPlayer.volume = volume;
        volumeBar.style.width = `${volume * 100}%`;
        
        if (volume === 0) {
            volumeIcon.className = 'fa-solid fa-volume-xmark';
        } else if (volume < 0.5) {
            volumeIcon.className = 'fa-solid fa-volume-low';
        } else {
            volumeIcon.className = 'fa-solid fa-volume-high';
        }
    });

    // Buttons
    playBtn.addEventListener('click', togglePlay);
    nextBtn.addEventListener('click', playNext);
    prevBtn.addEventListener('click', playPrev);

    // Search functionality
    searchInput.addEventListener('input', (e) => {
        const query = e.target.value.toLowerCase();
        const filteredSongs = songs.filter(song => 
            song.title.toLowerCase().includes(query) || 
            song.artist.toLowerCase().includes(query)
        );
        renderSongs(filteredSongs);
    });

    // Keyboard shortcuts
    document.addEventListener('keydown', (e) => {
        if (e.code === 'Space' && e.target === document.body) {
            e.preventDefault();
            togglePlay();
        }
    });
});
