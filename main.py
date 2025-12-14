#Создано Белкиным Никитой.
#Программа разделена на три части - бота, ГПТ, игру, - чтобы проще было разделять код друг от друга.
#Бот писался неделю для сдачи проекта, но из-за недостатка времени не были имплементированы все функции, которые изначально планировались (например, супер-крестьяни, мультиплеерная игра, препятсвия на карте, разнообразная местность)
#Сама игра представляет собой хеш-таблицу, в координаты которой забиваются значения об объекте.
#Ходы делаются поочерёдно, но очерёдность случайна, а отображение карты делается только после всех ходов в раунде.
#Так как для обозначения координат используются буквенные обозначения, а сама игровая зона ограничена стеной, то для правильной установки координат для внутриигровых объектов используются прибавления по +1/+2.
#Так как программа не планируется масштабироваться, то в функциях повсеместно используются глобальные переменные для простоты.

#         BBBBB  OOO  TTTTT
#         B  B  O   O   T
#         B B   O   O   T
#         B   B O   O   T
#         BBBBB  OOO    T
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message

#________________________VARIABLES________________________
#strings
str_NeuronewtworkThinks = ""
str_startOfTheBot = ""
str_listOfCommands = ""
str_botlaunch = ""
str_help = ""
str_changeLanguage = ""
str_YourMove = ""
str_GameIsRunningCurrently = ""
str_availableLanguages = "available Languages: \n/rus – русский \n/eng – english \n/deu – deutsch \n/bel – беларуская"
#others
BotIDstring = ""
user_id = 0
chat_id = 0
dp = Dispatcher()
b_languageIsSelected = False

#_________________________FUNCTIONS_________________________
@dp.message(F.text == "/start")
async def start(message: Message):
    global user_id, chat_id
    user_id = message.from_user.id
    print("ID: " + str(user_id))
    if b_languageIsSelected:
        await message.answer(str_startOfTheBot)
        await message.answer(printMap(MapInstance))
    else:
        await message.answer(str_availableLanguages)

async def send_auto_message(message: str):
    global user_id
    await bot.send_message(user_id, message)
    
@dp.message(F.text == "/restart")
async def restart(message: Message):
    reInitGame()

@dp.message(F.text == "/rus")
async def rus_language(message: Message):
    global str_NeuronewtworkThinks, playerInstance, GPT_playerInstance, str_inputIsWrongByLetters, str_NoFriendliesNearby, str_ObstacleOnField, str_NumberOfScore, str_HumanPlayer, str_AIPlayer, str_gameHasEnded, str_GameIsRunningCurrently, str_hasWon, b_languageIsSelected, str_startOfTheBot, str_listOfCommands, str_botlaunch, str_help, str_changeLanguage, str_changeLanguage, str_YourMove, str_numOfPlayersthisNumOfPlayersIsNotSupported, str_inputIsWrongByNumber, str_inputIsTooBig
    b_languageIsSelected = True
    str_NeuronewtworkThinks = "Нейросеть думает..."
    str_startOfTheBot = "Приветствую тебя в игре! Здесь тебе понадобится победить нейросеть, захватив пшеницы больше, чем сама машина. Сбор пшеницы происходит вокруг каждого нового крестьянина на все четыре стороны, но ставить новых крестьян можно только исключительно вертикально или горизонтально от уже имеющихся. Ставить крестьянина на крестьянина нельзя. Ходы делают все одновременно, но их очерёдность определяется случайным образом. Для большей информации напишите команду /help"
    str_listOfCommands = "Список команд:"
    str_botlaunch = "запустить бота"
    str_help = "помощь"
    str_changeLanguage = "поменять язык"
    str_YourMove = "Ваш ход: "
    str_numOfPlayersthisNumOfPlayersIsNotSupported = "Такое количество игроков не поддерживается игрой."
    str_inputIsWrongByNumber = "Число полученных координат некорректно. Вам следует написать только две координаты XY без скобок, пробелов и запятых."
    str_inputIsTooBig = "Полученные координаты выходят за границы игровой карты. Пожалуйста, дайте две координаты XY, которые будут находиться в пределах игровой зоны."
    str_inputIsWrongByLetters = "Введённые символы не относятся к системе координат. Пожалуйста, введите те две координаты XY, которые присутствуют в пределах игровой зоны."
    str_NoFriendliesNearby = "Поблизости введённых Вами координат отсутствуют любые Ваши крестьяне. Вы можете занимать только те области, которые соприкасаются с уже имеющимися у Вас территориями."
    str_ObstacleOnField = "Введёнными Вами координаты уже заняты. Вы не можете поставить там своего крестьянина."
    str_NumberOfScore = "Количество очков - "
    str_HumanPlayer = "Человек: "
    str_AIPlayer = "Машина: "
    str_gameHasEnded = "Игра завершена! В текущей сессии побеждает"
    str_hasWon = " победитель!"
    str_GameIsRunningCurrently = "В данный момент всё ещё происходит вычисление ходов. Пожалуйста, подождите."
    playerInstance.name = str_HumanPlayer
    GPT_playerInstance.name = str_AIPlayer    
    await message.answer(str_startOfTheBot)
    user_id = message.from_user.id
    await message.answer(printMap(MapInstance))


@dp.message(F.text == "/deu")
async def deu_language(message: Message):
    global str_NeuronewtworkThinks, playerInstance, GPT_playerInstance, str_inputIsWrongByLetters, str_NoFriendliesNearby, str_ObstacleOnField, str_NumberOfScore, str_HumanPlayer, str_AIPlayer, str_gameHasEnded, str_GameIsRunningCurrently, str_hasWon, b_languageIsSelected, str_startOfTheBot, str_listOfCommands, str_botlaunch, str_help, str_changeLanguage, str_changeLanguage, str_YourMove, str_numOfPlayersthisNumOfPlayersIsNotSupported, str_inputIsWrongByNumber, str_inputIsTooBig
    b_languageIsSelected = True
    str_NeuronewtworkThinks = "Das neuronale Netzwerk denkt..."
    str_startOfTheBot = "Willkommen im Spiel! Hier musst du das neuronale Netzwerk besiegen, indem du mehr Weizen sammelst als die Maschine selbst. Weizen wird um jeden neuen Bauern in alle vier Richtungen gesammelt, aber neue Bauern dürfen nur vertikal oder horizontal von bereits vorhandenen platziert werden. Du kannst keinen Bauern auf einen anderen Bauern setzen. Alle Züge werden gleichzeitig ausgeführt, aber ihre Reihenfolge wird zufällig bestimmt. Für weitere Informationen gib /help ein."
    str_listOfCommands = "Befehlsliste:"
    str_botlaunch = "den Bot starten"
    str_help = "Hilfe"
    str_changeLanguage = "Sprache ändern"
    str_YourMove = "Dein Zug: "
    str_numOfPlayersthisNumOfPlayersIsNotSupported = "Diese Spieleranzahl wird vom Spiel nicht unterstützt."
    str_inputIsWrongByNumber = "Die Anzahl der eingegebenen Koordinaten ist falsch. Du sollst nur zwei Koordinaten XY ohne Klammern, Leerzeichen oder Kommata eingeben."
    str_inputIsTooBig = "Die eingegebenen Koordinaten liegen außerhalb der Spielkarte. Bitte gib zwei XY-Koordinaten innerhalb des Spielfeldes an."
    str_inputIsWrongByLetters = "Die eingegebenen Zeichen gehören nicht zum Koordinatensystem. Bitte gib zwei XY-Koordinaten ein, die im Spielfeld vorhanden sind."
    str_NoFriendliesNearby = "In der Nähe der eingegebenen Koordinaten befinden sich keine deiner Bauern. Du kannst nur Felder besetzen, die an dein bestehendes Territorium angrenzen."
    str_ObstacleOnField = "Die eingegebenen Koordinaten sind bereits besetzt. Du kannst dort keinen Bauern setzen."
    str_NumberOfScore = "Punktzahl — "
    str_HumanPlayer = "Mensch: "
    str_AIPlayer = "Maschine: "
    str_gameHasEnded = "Das Spiel ist beendet! Der Gewinner dieser Sitzung ist "
    str_hasWon = " ist der Gewinner!"
    str_GameIsRunningCurrently = "Die Züge werden noch berechnet. Bitte warten."
    playerInstance.name = str_HumanPlayer
    GPT_playerInstance.name = str_AIPlayer    
    await message.answer(str_startOfTheBot)
    user_id = message.from_user.id
    await message.answer(printMap(MapInstance))


@dp.message(F.text == "/eng")
async def eng_language(message: Message):
    global str_NeuronewtworkThinks, playerInstance, GPT_playerInstance, str_inputIsWrongByLetters, str_NoFriendliesNearby, str_ObstacleOnField, str_NumberOfScore, str_HumanPlayer, str_AIPlayer, str_gameHasEnded, str_GameIsRunningCurrently, str_hasWon, b_languageIsSelected, str_startOfTheBot, str_listOfCommands, str_botlaunch, str_help, str_changeLanguage, str_changeLanguage, str_YourMove, str_numOfPlayersthisNumOfPlayersIsNotSupported, str_inputIsWrongByNumber, str_inputIsTooBig
    b_languageIsSelected = True
    str_NeuronewtworkThinks = "The neural network thinks..."
    str_startOfTheBot = "Welcome to the game! Here you’ll need to defeat the neural network by collecting more wheat than the machine itself. Wheat is gathered around every new peasant in all four directions, but new peasants can only be placed strictly vertically or horizontally from already existing ones. You cannot place a peasant on another peasant. All moves are made simultaneously, but their order is determined randomly. For more information, type /help."
    str_listOfCommands = "Commands:"
    str_botlaunch = "start the bot"
    str_help = "help"
    str_changeLanguage = "change language"
    str_YourMove = "Your move:"
    str_numOfPlayersthisNumOfPlayersIsNotSupported = "This number of players is not supported by the game."
    str_inputIsWrongByNumber = "The number of received coordinates is incorrect. You should write only two coordinates XY without brackets, spaces or commas."
    str_inputIsTooBig = "The received coordinates are outside the game map. Please provide two XY coordinates that are within the game zone."
    str_inputIsWrongByLetters = "The entered characters do not belong to the coordinate system. Please enter two XY coordinates that exist within the game area."
    str_NoFriendliesNearby = "There are no nearby peasants of yours next to the coordinates you entered. You can occupy only those areas that touch your existing territory."
    str_ObstacleOnField = "The coordinates you entered are already occupied. You cannot place your peasant there."
    str_NumberOfScore = "Score — "
    str_HumanPlayer = "Human: "
    str_AIPlayer = "Machine: "
    str_gameHasEnded = "The game is over! The winner of this session is "
    str_hasWon = " is the winner!"
    str_GameIsRunningCurrently = "The moves are still being calculated. Please wait."
    playerInstance.name = str_HumanPlayer
    GPT_playerInstance.name = str_AIPlayer       
    await message.answer(str_startOfTheBot)
    user_id = message.from_user.id
    await message.answer(printMap(MapInstance))

    
@dp.message(F.text == "/bel")
async def bel_language(message: Message):
    global str_NeuronewtworkThinks, playerInstance, GPT_playerInstance, str_inputIsWrongByLetters, str_NoFriendliesNearby, str_ObstacleOnField, str_NumberOfScore, str_HumanPlayer, str_AIPlayer, str_gameHasEnded, str_GameIsRunningCurrently, str_hasWon, b_languageIsSelected, str_startOfTheBot, str_listOfCommands, str_botlaunch, str_help, str_changeLanguage, str_changeLanguage, str_YourMove, str_numOfPlayersthisNumOfPlayersIsNotSupported, str_inputIsWrongByNumber, str_inputIsTooBig
    b_languageIsSelected = True
    str_NeuronewtworkThinks = "Нейрасетка думае..."
    str_startOfTheBot = "Вітаю цябе ў гульні! Тут табе трэба перамагчы нейрасетку, сабраўшы пшаніцы больш, чым сама машына. Пшаніца збіраецца вакол кожнага новага селяніна з чатырох бакоў, але ставіць новых сялян можна толькі строга вертыкальна або гарызантальна ад ужо наяўных. Нельга ставіць селяніна на селяніна. Хады робяцца адначасова, але іх чарговасць вызначаецца выпадкова. Для дадатковай інфармацыі напішы каманду /help."
    str_listOfCommands = "Спіс каманд:"
    str_botlaunch = "запусціць бота"
    str_help = "дапамога"
    str_changeLanguage = "змяніць мову"
    str_YourMove = "Твой ход: "
    str_numOfPlayersthisNumOfPlayersIsNotSupported = "Такая колькасць гульцоў не падтрымліваецца гульнёй."
    str_inputIsWrongByNumber = "Колькасць атрыманых каардынат некарэктная. Вам трэба напісаць толькі дзве каардынаты XY без дужак, прабелаў і косак."
    str_inputIsTooBig = "Атрыманныя каардынаты выходзяць за межы гульнявой мапы. Калі ласка, увядзіце дзве каардынаты XY у межах гульнявой зоны."
    str_inputIsWrongByLetters = "Уведзеныя сімвалы не адносяцца да сістэмы каардынат. Калі ласка, увядзіце дзве каардынаты XY, якія прысутнічаюць у межах гульнявой зоны."
    str_NoFriendliesNearby = "Паблізу ўведзеных вамі каардынат няма ніводнага вашага селяніна. Вы можаце займаць толькі тыя вобласці, што датыкаюцца вашых цяперашніх тэрыторый."
    str_ObstacleOnField = "Уведзеныя вамі каардынаты ўжо заняты. Нельга паставіць там свайго селяніна."
    str_NumberOfScore = "Колькасць ачкоў — "
    str_HumanPlayer = "Чалавек: "
    str_AIPlayer = "Машына: "
    str_gameHasEnded = "Гульня завершана! У гэтай сесіі перамагае "
    str_hasWon = " пераможца!"
    str_GameIsRunningCurrently = "У гэты момант яшчэ адбываецца разлік хадоў. Калі ласка, пачакайце."
    playerInstance.name = str_HumanPlayer
    GPT_playerInstance.name = str_AIPlayer
      
    await message.answer(str_startOfTheBot)
    user_id = message.from_user.id
    await message.answer(printMap(MapInstance))


@dp.message(F.text == "/help")
async def help(message: Message):
    global user_id
    user_id = message.from_user.id
    await message.answer(str_listOfCommands + "\n/start – " + str_botlaunch + "\n/help – " + str_help + "\n/restart")


@dp.message(F.text)
async def moveFromUser(message: Message):
    global gameIsRunning
    if not gameIsRunning:
        gameIsRunning = True
        user_text = message.text
        await message.answer(str_YourMove + user_text + "\n" + str_NeuronewtworkThinks)
        gameLoop(user_text)
        await message.answer(printMap(MapInstance) + "\n" + printScore())
    else:
        await message.answer(str_GameIsRunningCurrently)


async def send_message_to_user(message_text: str):
    await user_id.send_message(chat_id=chat_id, text=message_text)




#         GGGGG PPPP TTTTT
#         G     P  P   T
#         G GGG PPPP   T
#         G   G P      T
#         GGGGG P      T
from g4f.client import Client
#________________________VARIABLES________________________
client = Client()
GPT_setOfFields = []
GPT_Coordinates = ""


#_________________________FUNCTIONS_________________________
def gpt_make_move() -> None:
    global GPT_Coordinates, GPT_setOfFields
    GPT_Coordinates = ""
    GPT_setOfFields = []
    for peasant in GPT_playerInstance.peasants:
        if (MapInstance.landscape[peasant[0]][peasant[1]].owner == GPT_playerInstance.ID):
            #print((returnVertAndHorizFiels(peasant[1] - 1, peasant[0] - 1))) 
            #print(letters[peasant[1] - 1], letters[peasant[0] - 1]) # locationOfPeasants
            fields = returnVertAndHorizFiels(MapInstance.landscape[peasant[0]][peasant[1]].y, MapInstance.landscape[peasant[0]][peasant[1]].x)
            for field in fields:
                if not field.obstacle:
                    #print("Свободные клетки: " + letters[i.x - 1], letters[i.y - 1])
                    GPT_setOfFields.append(field)
    GPT_setOfFields = list(set(GPT_setOfFields)) 
    for field in GPT_setOfFields:
        GPT_Coordinates = GPT_Coordinates + " " + letters[field.x - 1] + letters[field.y - 1]        
    GameField = "\n" + printMap(MapInstance) + "\n" 
    prompt = "Ты — интеллект соревновательной компьютерной игры на два человека, в которой победой является набор большего числа очков, чем у твоего оппонента. Очки набираются за счёт сбора пшеницы на поле. Пшеница на игровой карте будет отображаться знаком '+'. Собирается пшеница путём постановки крестьянина на поле пшеницы или путём постановки крестьянина вплотную вертикально, горизонтально или наискосок от поля пшеницы('☻' - твой крестьянин. '☺' - крестьянин твоего оппонента). После сбора пшеницы она исчезает с поля и получить очки за неё больше нельзя будет, на поле образуется пустое пространство символом ' '. Ставить новых крестьян можно только вертикально или горизонтально (но не вертикально!) вплотную к уже имеювщимся у тебя любым крестьянином. Ставить крестьянина на крестьянина нельзя. Недоступные области отображаются знаком '≠', туда ставить крестьянина нельзя. Сверху и слева расположены буквы(a,b,c,d...), при сочетании они образуют координату. Сверху ось X, а слева ось Y. Координата считается по XY. Игровое поле сейчас выглядит так: "+ GameField + "Выбери координату для своего хода и напиши только эту координату из двух символов (XY) без комментариев. Доступные тебе сейчас координаты:" + GPT_Coordinates
    print(prompt)
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
        )
        moveLIST = [response.choices[0].message.content.strip()]
        print(moveLIST)
        GPT_playerInstance.setInput(GPT_playerInstance.ID, moveLIST)
    except Exception:
        print(response.choices[0].message.content.strip())
        print("ОШИБКА С GPT")
        GPT_playerInstance.setAutomaticMove()
            



#         GGGGG     A     M       M  EEEEEE
#         G        A A    M M   M M  E
#         G GGG   AAAAA   M   M   M  EEEEEE
#         G   G  A     A  M       M  E
#         GGGGG A       A M       M  EEEEEE
import random
#________________________VARIABLES________________________
#images
img_StandardField = "+"
img_Obstacle = "≠"
img_Empty = " "
img_PeasantONE = "☺"
img_PeasantTWO = "☻"

#lists
letters = ('≠', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
           'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'P',
           'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z')
players = []

#strings
str_numOfPlayersthisNumOfPlayersIsNotSupported = ""
str_inputIsWrongByNumber = ""
str_inputIsTooBig = ""
str_inputIsWrongByLetters = ""
str_NoFriendliesNearby = ""
str_ObstacleOnField = ""
str_NumberOfScore = ""
str_HumanPlayer = ""
str_AIPlayer = ""
str_gameHasEnded = ""
str_hasWon = ""


#others
height = 0
width = 0
totalScore = 0
gameIsRunning = False

#_________________________CLASSES_________________________
class Color: #не используется на данный момент
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    RESET = '\033[0m'


class Field(object):
    owner = -1
    image = img_Empty
    obstacle = False
    score = True
    x = 0
    y = 0
    def __init__(self, image, y, x):
        self.image = image
        self.y = y
        self.x = x
        
    def setAsEmpty(self, playerID) -> None:
        global totalScore
        if not self.obstacle:
            if self.score:
                self.score = False
                totalScore -= 1
                players[playerID].score += 1
            self.image = img_Empty
            
    def setAsObstacle(self, *image) -> None:
        self.image = image[0]
        self.obstacle = True
        self.score = False
        

class Peasant(object):
    owner = 0
    obstacle = True
    score = False
    image = img_PeasantONE
    x = 0
    y = 0
    def __init__(self, player, y, x):
        self.owner = player
        self.y = y
        self.x = x
        if player == 0:
            self.image = img_PeasantONE
        else:
            self.image = img_PeasantTWO

    def setAsEmpty(self, playerID) -> None:
        pass        


class Player(object):
    name = "unknown"
    ID = 0
    score = 0
    lastInput = ""
    peasants = []
    isAI = False
    YouCanMove = False
    b_CanAutomaticMove = True
    def __init__(self, ID, name, isAI):
        self.ID = ID
        self.name = name
        players.append(self)
        self.isAI = isAI
    def setInput(self, playerID, string) -> None:
        global letters
        print("Инпут: " + str(string) + str(len(string)))
        if string != "pass":
            try:
                print(string[0][1]) #проверка
                if string[0][1] in letters: 
                    index = letters.index(string[0][1])
                    print(f"Индекс {string[0][1]} под номером {index}")
                else:
                    print(f"{string[0][1]} отсутствует.")
                print(string[0])
                x = letters.index(string[0][0]) + 1
                print("x: " + str(x))
                y = letters.index(string[0][1]) + 1
                print("y: " + str(y))
                if MapInstance.landscape[y][x].obstacle == False:
                    if (len(string) == 1):
                        if y > height + 1 or x > width + 1:
                            print(str_inputIsTooBig) #error
                            asyncio.create_task(self.handleErrorMessage(str_inputIsTooBig))
                        else:
                            FriendlyIsNearby = False
                            AllNearFields = returnVertAndHorizFiels(y, x)
                            for i in range(len(AllNearFields)):
                                if AllNearFields[i].owner == playerID:
                                    FriendlyIsNearby = True
                            if FriendlyIsNearby:
                                setPeasant(playerID, y, x, True)
                                return None
                            else:
                                print(str_NoFriendliesNearby)#error
                                asyncio.create_task(self.handleErrorMessage(str_NoFriendliesNearby))
                    else:
                        print(str_inputIsWrongByNumber) #error
                        asyncio.create_task(self.handleErrorMessage(str_inputIsWrongByNumber))
                else:
                    print(str_ObstacleOnField) #error
                    asyncio.create_task(self.handleErrorMessage(str_ObstacleOnField))
            except:
                print(str_inputIsWrongByLetters) #error
                asyncio.create_task(self.handleErrorMessage(str_inputIsWrongByLetters))
        else:
            asyncio.create_task(self.handleErrorMessage("система: автоматический ход"))

            
    async def handleErrorMessage(self, message: str) -> None:
        global playerInstance
        if self.b_CanAutomaticMove:
            self.b_CanAutomaticMove = False
            self.setAutomaticMove()
        if (self.ID == playerInstance.ID):
            await send_auto_message(message)
      
        
    def setAutomaticMove(self):
        l_Coordinates = ""
        l_setOfFields = []
        for peasant in self.peasants:
            if (MapInstance.landscape[peasant[0]][peasant[1]].owner == self.ID):
                fields = returnVertAndHorizFiels(MapInstance.landscape[peasant[0]][peasant[1]].y, MapInstance.landscape[peasant[0]][peasant[1]].x)
                for field in fields:
                    if not field.obstacle:
                        l_setOfFields.append(field)
        l_setOfFields = list(set(l_setOfFields)) 
        for field in l_setOfFields:
            l_Coordinates = l_Coordinates + " " + letters[field.x - 1] + letters[field.y - 1]
        outputMove = random.choice(l_setOfFields)
        str_outputMove = letters[outputMove.x - 1] + letters[outputMove.y - 1]
        print("Автоматический ход: " + str_outputMove)
        self.setInput(self.ID, str_outputMove)
        
        
        
class Map(object):
    size = 0
    landscape = []
    def __init__(self, *size) -> None:
        self.size = size[0]
    def addLandscape(self, height, width) -> None:
        for h in range(height + 3):
            fieldList = []
            for w in range(width + 3):
                fieldList.append(Field(img_StandardField, h, w))
            MapInstance.landscape.append(fieldList)

        for i in range(1, height + 3, 1):
            MapInstance.landscape[i][1].setAsObstacle(str(letters[i - 1]))
            MapInstance.landscape[i][0].setAsObstacle(img_Obstacle)
            MapInstance.landscape[i][width + 2].setAsObstacle(img_Obstacle)
        for i in range(1, width + 3, 1):
            MapInstance.landscape[1][i].setAsObstacle(str(letters[i - 1]))
            MapInstance.landscape[height + 2][i].setAsObstacle(img_Obstacle)
            MapInstance.landscape[0][i].setAsObstacle(img_Obstacle)
        MapInstance.landscape[0][0].setAsObstacle(img_Obstacle)
        MapInstance.landscape[height + 2][0].setAsObstacle(img_Obstacle)
        MapInstance.landscape[1][width + 2].setAsObstacle(img_Obstacle)


#_________________________FUNCTIONS_________________________
def printMap(Map) -> print:
    localString = ""
    for height in Map.landscape:
        localString = localString + "\n"
        for item in height:            
            localString = localString + item.image
    return localString


def setPeasant(playerID, height, width, destroyFields):
    global totalScore
    if MapInstance.landscape[height][width].score == True:
        MapInstance.landscape[height][width].score == False
        totalScore -= 1        
    MapInstance.landscape[height][width] = Peasant(playerID, height, width)
    players[playerID].peasants.append([height, width])
    if destroyFields:
        AllNearFields = returnAllNearFiels(height, width)
        for i in range(len(AllNearFields)):
            AllNearFields[i].setAsEmpty(playerID)
    checkTotalScore()

        
def setStartingPosition(numOfPlayers) -> None:
    if numOfPlayers == 2:
        setPeasant(players[0].ID, height + 1, 2, False)
        print(players[0].ID)
        setPeasant(players[1].ID, 2, width + 1, False)
    else:
        print(str_numOfPlayersthisNumOfPlayersIsNotSupported)


def returnAllNearFiels(height, width) -> list:
    FieldsNearby = [
        MapInstance.landscape[height - 1][width - 1],
        MapInstance.landscape[height - 1][width] ,
        MapInstance.landscape[height - 1][width + 1],
                    
        MapInstance.landscape[height][width - 1],
        MapInstance.landscape[height][width + 1],

        MapInstance.landscape[height + 1][width - 1],
        MapInstance.landscape[height + 1][width],
        MapInstance.landscape[height + 1][width + 1]
        ]
    return FieldsNearby


def returnVertAndHorizFiels(height, width) -> list:
    FieldsNearby = [
        MapInstance.landscape[height - 1][width] ,
        MapInstance.landscape[height][width - 1],
        MapInstance.landscape[height][width + 1],
        MapInstance.landscape[height + 1][width]
        ]
    return FieldsNearby


def setMapSize(y, x) -> None:
    global totalScore, height, width, players
    height = y
    width = x
    totalScore = (y * x) - 2
    MapInstance.addLandscape(x, y)

    
def printScore() -> str:
    string = ""
    for player in range(len(players)):
        string = string + "\n" + (players[player].name + str_NumberOfScore + str(players[player].score))
    return string


def checkTotalScore() -> None:
    global totalScore
    if totalScore <= 1:
        print(findWinner() + str_hasWon)
        asyncio.create_task(send_auto_message(findWinner() + str_hasWon))
        

def findWinner() -> str:
    global gameIsRunning, players
    gameIsRunning = False
    #reInitGame()
    print(str(players[0].score) + " и " + str(players[1].score))
    if players[0].score > players[1].score:
        return(players[0].name)   
    if players[1].score > players[0].score:
        return(players[1].name)
    else:
        return("draw")


def findAllAvailableFields() -> list:
    availableFields = []
    return availableFields

def gameLoop(*UserMove) -> None:
    global gameIsRunning, playerInstance, GPT_playerInstance
    gameIsRunning = True
    if (random.choice([True, False])):
        playerInstance.setInput(playerInstance.ID, UserMove)
        gpt_make_move()
    else:
        gpt_make_move()
        playerInstance.setInput(playerInstance.ID, UserMove)
    gameIsRunning = False
    playerInstance.b_CanAutomaticMove = True
    GPT_playerInstance.b_CanAutomaticMove = True
    print(printMap(MapInstance))
    print(printScore())


def reInitGame():
    playerInstance.score = 0
    playerInstance.peasants = []
    GPT_playerInstance.score = 0
    GPT_playerInstance.peasants = []
    MapInstance.landscape = []
    setMapSize(7,7)
    setStartingPosition(2)
#________________________INITIALIZATION________________________
MapInstance = Map(5)
playerInstance = Player(len(players), str_HumanPlayer, False)
GPT_playerInstance = Player(len(players), str_AIPlayer, True)
players = [playerInstance, GPT_playerInstance]
BotIDstring = input("Введите ID Вашего бота для начала работы программы :")
#BotIDstring = ""
reInitGame()

bot = Bot(token=BotIDstring)

async def main():
    await dp.start_polling(bot)
    
if __name__ == "__main__":
    asyncio.run(main())
