#!/usr/bin/env python3
"""
🤖 Robô de Playlist do Spotify
Executa automaticamente a criação de playlist baseada na configuração
"""

from spotify_client import PlaylistRobot
from config import PLAYLIST_NAME, MUSICAS, PLAYLIST_DESCRIPTION, PLAYLIST_PUBLIC, MAX_RESULTS_PER_SEARCH

def main():
    """Função principal que executa o robô de playlist"""
    print("🎵 ROBÔ DE PLAYLIST DO SPOTIFY")
    print("=" * 50)
    
    try:
        # Inicializa o robô
        print("🔧 Inicializando robô...")
        robot = PlaylistRobot()
        print("✅ Robô inicializado com sucesso!")
        
        # Mostra configuração atual
        print(f"\n📋 CONFIGURAÇÃO ATUAL:")
        print(f"   Nome da playlist: {PLAYLIST_NAME}")
        print(f"   Descrição: {PLAYLIST_DESCRIPTION}")
        print(f"   Pública: {'Sim' if PLAYLIST_PUBLIC else 'Não'}")
        print(f"   Músicas a procurar: {len(MUSICAS)}")
        
        # Confirma antes de executar
        print(f"\n❓ Deseja criar a playlist com essas configurações?")
        resposta = input("Digite 's' para sim ou 'n' para não: ").strip().lower()
        
        if resposta not in ['s', 'sim', 'y', 'yes']:
            print("❌ Operação cancelada pelo usuário.")
            return
        
        # Executa a criação da playlist
        print(f"\n🚀 Executando robô...")
        playlist, found_tracks, not_found = robot.create_playlist_from_music_list(
            playlist_name=PLAYLIST_NAME,
            music_list=MUSICAS,
            description=PLAYLIST_DESCRIPTION,
            public=PLAYLIST_PUBLIC,
            max_results=MAX_RESULTS_PER_SEARCH
        )
        
        # Resultado final
        print(f"\n🎉 PLAYLIST CRIADA COM SUCESSO!")
        print(f"📝 Nome: {playlist['name']}")
        print(f"🔗 URL: {playlist['external_urls']['spotify']}")
        print(f"🎵 Músicas adicionadas: {len(found_tracks)}")
        
        if not_found:
            print(f"\n⚠️ MÚSICAS NÃO ENCONTRADAS:")
            for music in not_found:
                print(f"   - {music}")
            print(f"\n💡 Dica: Verifique a grafia dos nomes das músicas no arquivo config.py")
        
    except Exception as e:
        print(f"❌ ERRO: {e}")
        print(f"\n🔧 Verifique se:")
        print(f"   1. O arquivo .env está configurado corretamente")
        print(f"   2. Suas credenciais do Spotify estão válidas")
        print(f"   3. Você tem conexão com a internet")
        print(f"   4. O arquivo config.py tem músicas válidas")

if __name__ == "__main__":
    main()
