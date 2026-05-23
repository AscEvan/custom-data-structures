# 23-05-2026
# 3.12.3

# playlist 
class Song:
    def __init__(self, title, artist, next_song=None):
        self.title = title
        self.artist = artist
        self.next_song = next_song

class Playlist:
    def __init__(self, name, next_song=None):
        self.name = name
        self.next_song = next_song

    def __str__(self):
        current = self.next_song
        next = current.next_song
        return (f'Playlist : {self.name}\
            \n\tCurrent play \t: {current.title} - {current.artist}\
            \n\tNext \t\t: {next.title} - {next.artist}')

    def add_song(self, song):
        if self.next_song is None:
            self.next_song = song
        else:
            current = self.next_song
            while current.next_song is not None:
                current = current.next_song
            current.next_song = song

def playlist_main():
    # song and artist
    songs = {
        'kita' : 'dewa 19',
        'sephia' : 'sheila on 7',
        'hujan' : 'padi',
        'takkan pernah ada' : 'gigi',
        'dewi' : 'dewa 19',
        'pupus' : 'dewa 19',
        'cinta' : 'sheila on 7',
        'anak jalanan' : 'padi',
        
    }
    
    goat = Playlist('2011 i thin')
    # randomize songs
    for title, artist in random.sample(list(songs.items()), k=5):
        song = Song(title, artist)
        goat.add_song(song)
        
    print(goat)
    
if __name__ == '__main__':
    playlist_main()