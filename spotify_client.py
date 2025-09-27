import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente
load_dotenv()

class PlaylistRobot:
    def __init__(self):
        """Inicializa o robô de playlist do Spotify"""
        self.client_id = os.getenv('SPOTIFY_CLIENT_ID')
        self.client_secret = os.getenv('SPOTIFY_CLIENT_SECRET')
        self.redirect_uri = os.getenv('SPOTIFY_REDIRECT_URI', 'http://127.0.0.1:8888/callback')
        
        if not self.client_id or not self.client_secret:
            raise ValueError("SPOTIFY_CLIENT_ID e SPOTIFY_CLIENT_SECRET devem estar definidos no arquivo .env")
        
        # Inicializa o cliente com autenticação do usuário
        self.sp = self._authenticate()
    
    def _authenticate(self):
        """Autentica com a API do Spotify"""
        try:
            # Escopo necessário para criar e gerenciar playlists
            scope = "playlist-modify-public playlist-modify-private user-read-email"
            
            auth_manager = SpotifyOAuth(
                client_id=self.client_id,
                client_secret=self.client_secret,
                redirect_uri=self.redirect_uri,
                scope=scope
            )
            
            sp = spotipy.Spotify(auth_manager=auth_manager)
            return sp
            
        except Exception as e:
            raise Exception(f"Erro na autenticação: {e}")
    
    def search_track(self, query, limit=5):
        """Busca por uma música no Spotify"""
        try:
            results = self.sp.search(q=query, type='track', limit=limit)
            tracks = results['tracks']['items']
            
            if not tracks:
                return None
            
            # Retorna a primeira música encontrada
            return tracks[0]
            
        except Exception as e:
            print(f"Erro ao buscar música '{query}': {e}")
            return None
    
    def create_playlist(self, name, description="", public=True):
        """Cria uma nova playlist"""
        try:
            user_id = self.sp.current_user()['id']
            playlist = self.sp.user_playlist_create(
                user=user_id,
                name=name,
                public=public,
                description=description
            )
            
            print(f"✅ Playlist '{name}' criada com sucesso!")
            print(f"🔗 URL: {playlist['external_urls']['spotify']}")
            
            return playlist
            
        except Exception as e:
            raise Exception(f"Erro ao criar playlist: {e}")
    
    def add_tracks_to_playlist(self, playlist_id, track_ids):
        """Adiciona músicas a uma playlist"""
        try:
            if not track_ids:
                print("⚠️ Nenhuma música válida para adicionar.")
                return False
                
            result = self.sp.playlist_add_items(playlist_id, track_ids)
            print(f"✅ {len(track_ids)} música(s) adicionada(s) à playlist!")
            return True
            
        except Exception as e:
            print(f"❌ Erro ao adicionar músicas: {e}")
            return False
    
    def create_playlist_from_music_list(self, playlist_name, music_list, description="", public=True, max_results=5):
        """Cria uma playlist automaticamente baseada em uma lista de músicas"""
        print(f"🤖 Iniciando criação da playlist '{playlist_name}'...")
        print(f"📝 Procurando {len(music_list)} música(s)...")
        
        # Lista para armazenar IDs das músicas encontradas
        found_track_ids = []
        not_found_musics = []
        
        # Busca cada música da lista
        for i, music_query in enumerate(music_list, 1):
            print(f"🔍 [{i}/{len(music_list)}] Buscando: {music_query}")
            
            track = self.search_track(music_query, max_results)
            
            if track:
                found_track_ids.append(track['id'])
                artists = ", ".join([artist['name'] for artist in track['artists']])
                print(f"   ✅ Encontrada: {track['name']} - {artists}")
            else:
                not_found_musics.append(music_query)
                print(f"   ❌ Não encontrada: {music_query}")
        
        if not found_track_ids:
            raise Exception("❌ Nenhuma música foi encontrada! Verifique os nomes das músicas.")
        
        # Cria a playlist
        print(f"\n📝 Criando playlist '{playlist_name}'...")
        playlist = self.create_playlist(playlist_name, description, public)
        
        # Adiciona as músicas encontradas
        print(f"\n🎵 Adicionando {len(found_track_ids)} música(s) à playlist...")
        success = self.add_tracks_to_playlist(playlist['id'], found_track_ids)
        
        # Relatório final
        print(f"\n📊 RELATÓRIO FINAL:")
        print(f"✅ Músicas adicionadas: {len(found_track_ids)}")
        if not_found_musics:
            print(f"❌ Músicas não encontradas: {len(not_found_musics)}")
            for music in not_found_musics:
                print(f"   - {music}")
        
        return playlist, found_track_ids, not_found_musics