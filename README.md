# CNN_tiny
# CNN Tiny — Classificador de Parafusos

Projeto desenvolvido para a disciplina de Computação Visual, com o objetivo de identificar diferentes tipos de cabeças de parafusos utilizando uma Rede Neural Convolucional (CNN) e a câmera do computador.

## Classes reconhecidas

O modelo foi treinado para classificar imagens em quatro categorias:

- **Parafuso Fenda**
- **Parafuso Phillips**
- **Parafuso Allen**
- **Background** — imagens sem parafusos

## Tecnologias utilizadas

- Python 3.11
- TensorFlow 2.15.1
- OpenCV
- NumPy
- Teachable Machine

## Estrutura do projeto

```text
CNN_tiny/
├── modelo/
│   ├── keras_model.h5
│   └── labels.txt
├── main.py
├── classificador.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requisitos

Antes de executar o projeto, é necessário ter instalado:

- Python 3.11
- Git
- Uma webcam conectada ao computador

## Instalação e configuração

### 1. Clone o repositório

```bash
git clone https://github.com/lilydias/CNN_tiny.git
```

Entre na pasta do projeto:

```bash
cd CNN_tiny
```

### 2. Crie um ambiente virtual

No Windows, execute:

```powershell
py -3.11 -m venv venv-tm
```

### 3. Ative o ambiente virtual

```powershell
.\venv-tm\Scripts\Activate.ps1
```

Após a ativação, o terminal deverá apresentar o nome do ambiente virtual no início da linha.

### 4. Instale as dependências

Com o ambiente virtual ativado, execute:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Verifique os arquivos do modelo

Certifique-se de que os arquivos `keras_model.h5` e `labels.txt` estão dentro da pasta `modelo/`.

O arquivo `keras_model.h5` contém a arquitetura e os pesos da rede neural, enquanto o `labels.txt` contém os nomes das classes utilizadas na classificação.

## Execução

Com o ambiente virtual ativado e as dependências instaladas, execute:

```bash
python main.py
```

A aplicação abrirá a webcam e realizará a classificação das imagens capturadas em tempo real.

Para encerrar a execução, pressione a tecla **Q** na janela da webcam.

## Funcionamento do classificador

A imagem capturada pela webcam passa pelas seguintes etapas:

1. Conversão do formato de cor BGR para RGB.
2. Redimensionamento da imagem para 224 × 224 pixels.
3. Normalização dos valores dos pixels para o intervalo de -1 a 1.
4. Envio da imagem pré-processada para a CNN.
5. Identificação da classe com maior valor de previsão.
6. Exibição da classe reconhecida e do nível de confiança.

## Observações

- O ambiente virtual `venv-tm` não deve ser enviado ao repositório Git.
- O arquivo `.gitignore` deve ignorar ambientes virtuais e arquivos temporários do Python.
- A classificação pode variar conforme a iluminação, a distância da câmera e o posicionamento do parafuso.
- Recomenda-se utilizar boa iluminação e manter o parafuso visível no enquadramento da câmera.

## Disciplina

Visão Computacional

**Projeto:** CNNs para Objetos Pequenos — Classificação de Cabeças de Parafusos
