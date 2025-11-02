from pgzero.loaders import sounds

# ======== GLOBAL ========= #

mute = False
music_volume = 0.5  
sfx_volume = 0.5
ambience_channel = None

# ======== FUNCTIONS ========= #

def play_ambience():
    global ambience_channel
    if mute:
        return
    try:
        ambience_channel = sounds.ambience.play(-1) 
        ambience_channel.set_volume(music_volume)
    except Exception as e:
        print("Error playing ambience:", e)

def stop_ambience():
    try:
        sounds.ambience.stop()
    except Exception as e:
        print("Error", e)

def play_piece_move():
    if mute:
        return
    try:
        ch = sounds.move.play()
        ch.set_volume(sfx_volume)
    except Exception as e:
        print("Error", e)


def set_music_volume(percent):
    global music_volume, ambience_channel
    music_volume = max(0.0, min(1.0, percent / 100))
    try:
        if ambience_channel:
            ambience_channel.set_volume(music_volume)
    except:
        pass


def set_sfx_volume(percent):
    global sfx_volume
    sfx_volume = max(0.0, min(1.0, percent / 100))


def toggle_mute():
    global mute
    mute = not mute
    if mute:
        stop_ambience()
        print("NO MORE SOUNDS")
    else:
        play_ambience()
        print("CLEANING SOUNDS")
