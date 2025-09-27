# 🤖 Robô de Playlist do Spotify

Um robô Python simples que cria playlists automaticamente no Spotify baseado em uma lista de músicas que você define.

## 🚀 Instalação e Configuração

### 1. Clone o Repositório
```bash
git clone https://github.com/SEU_USUARIO/spotify-playlist-robot.git
cd spotify-playlist-robot
```

### 2. Instale as Dependências
```bash
pip install -r requirements.txt
```

### 3. Configure as Credenciais do Spotify

#### 3.1. Obtenha suas credenciais:
1. Acesse [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Faça login com sua conta Spotify
3. Clique em "Create App"
4. Preencha os dados:
   - **App name**: Python Spotify Robot
   - **App description**: Robô para criar playlists automaticamente
   - **Website**: http://localhost
   - **Redirect URI**: http://127.0.0.1:8888/callback
5. Copie o **Client ID** e **Client Secret**

#### 3.2. Configure o arquivo de credenciais:
```bash
# Copie o arquivo de exemplo
cp env.example .env

# Edite o arquivo .env com suas credenciais
# Substitua 'seu_client_id_aqui' e 'seu_client_secret_aqui'
```

### 4. Configure Sua Playlist
Edite o arquivo `config.py`:
```python
# Nome da playlist
PLAYLIST_NAME = "Minha Playlist Personalizada"

# Lista de músicas (formato: "Nome da Música - Nome do Artista")
MUSICAS = [
    "Bohemian Rhapsody - Queen",
    "Shape of You - Ed Sheeran",
    "Blinding Lights - The Weeknd"
]
```

### 5. Execute o Robô
```bash
python main.py
```

## 📁 Estrutura do Projeto

```
spotify-playlist-robot/
├── main.py              # Script principal que executa o robô
├── spotify_client.py    # Cliente do Spotify (robô)
├── config.py            # Configuração da playlist e músicas
├── requirements.txt     # Dependências Python
├── env.example          # Exemplo de arquivo de credenciais
├── .gitignore          # Arquivos ignorados pelo Git
└── README.md           # Este arquivo
```

## 🎵 Funcionalidades

- ✅ Cria playlist automaticamente no Spotify
- ✅ Busca músicas pelo nome e artista
- ✅ Adiciona músicas encontradas à playlist
- ✅ Relatório detalhado de músicas encontradas/não encontradas
- ✅ Configuração simples via arquivo
- ✅ Suporte a playlists públicas e privadas

## 🔧 Como Funciona

1. **Você define** as músicas no arquivo `config.py`
2. **O robô busca** cada música no Spotify
3. **Cria a playlist** com o nome que você escolheu
4. **Adiciona automaticamente** todas as músicas encontradas
5. **Mostra um relatório** do que foi encontrado ou não

## ⚠️ Importante

- **NUNCA** commite o arquivo `.env` com suas credenciais reais
- O arquivo `.env` está no `.gitignore` para sua segurança
- Use sempre o `env.example` como referência

## 🐛 Troubleshooting

### Erro de Autenticação
- Verifique se as credenciais no `.env` estão corretas
- Certifique-se de que o Redirect URI está configurado no Spotify Dashboard

### Músicas Não Encontradas
- Verifique a grafia dos nomes das músicas
- Use o formato: "Nome da Música - Nome do Artista"
- Algumas músicas podem não estar disponíveis no Spotify

## 📝 Licença

Este projeto é de código aberto. Sinta-se à vontade para contribuir!
