let currentSong = null;
let currentIcon = null;

function toggleMusic(songId, button) {

    let song = document.getElementById(songId);
    let icon = button.querySelector("i");

    // Stop previous song
    if (currentSong && currentSong !== song) {
        currentSong.pause();
        currentSong.currentTime = 0;

        if (currentIcon) {
            currentIcon.classList.remove("fa-pause");
            currentIcon.classList.add("fa-play");
        }
    }

    // Play / Pause toggle
    if (song.paused) {

        song.play();

        icon.classList.remove("fa-play");
        icon.classList.add("fa-pause");

        currentSong = song;
        currentIcon = icon;

    } else {

        song.pause();

        icon.classList.remove("fa-pause");
        icon.classList.add("fa-play");

        currentSong = null;
        currentIcon = null;
    }

    // Reset icon when song ends
    song.onended = function () {
        icon.classList.remove("fa-pause");
        icon.classList.add("fa-play");
        currentSong = null;
        currentIcon = null;
    };
}