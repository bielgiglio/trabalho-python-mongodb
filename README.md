CRUD com Python e MongoDB
O que o projeto faz
Este projeto é a implementação das quatro operações básicas de um banco de dados, o CRUD (Create, Read, Update, Delete).

Foi utilizada a linguagem Python com a biblioteca pymongo para fazer a conexão com um banco de dados MongoDB hospedado na nuvem (Atlas). O arquivo main.py executa uma simulação completa: ele cria um usuário, lê os dados, atualiza a idade e depois o deleta, mostrando cada passo no terminal.

O que precisa para rodar
Python 3.6 ou mais novo.

Uma conta no MongoDB Atlas com um cluster criado (o plano grátis M0 serve).

O IP da sua máquina precisa estar liberado na seção "Network Access" do seu cluster no Atlas.

Passos para configurar
Clonar o repositório:

git clone <url-do-seu-repositorio>
cd <nome-da-pasta>

(Opcional) Criar e ativar um ambiente virtual (venv):

# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate

Instalar as dependências:
O único requisito é o pymongo. Para instalar, rode:

pip install -r requirements.txt

Configurar a String de Conexão (Passo mais importante!):

Abra o arquivo main.py.

Encontre a variável MONGO_URI.

Cole a sua string de conexão do Atlas no lugar da que está lá.

Lembre-se de trocar o <password> pela senha que você criou para o usuário do banco de dados.

Como executar
Depois de configurar a conexão, abra o terminal na pasta do projeto e rode o comando:

python main.py

O programa vai se conectar ao banco e mostrar o resultado de cada uma das operações CRUD na tela.