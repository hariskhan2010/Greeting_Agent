import tkinter as tk
from tkinter import ttk, messagebox
import random
from datetime import datetime

class GreetingAgent:
    def __init__(self, root):
        self.root = root
        self.root.title("Colorful Greeting Agent")
        self.root.geometry("600x500")

        # Set a colorful theme
        self.colors = [
            "#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4",
            "#FFEAA7", "#DDA0DD", "#98D8C8", "#F7DC6F",
            "#BB8FCE", "#85C1E9", "#F8C471", "#82E0AA"
        ]

        # Dictionary of greetings in different languages
        self.greetings = {
            "english": {
                "title": "Welcome to Greeting Agent!",
                "name_prompt": "Enter your name:",
                "language_prompt": "Enter language (english, spanish, french, german, italian, portuguese, chinese, japanese, korean, hindi):",
                "greeting_button": "Get Greeting!",
                "greetings": [
                    "Hello, {name}! 🌟\n\nHope you're having a fantastic day! Remember that every moment is a new opportunity to shine and make a difference.",
                    "Greetings, {name}! 🌟\n\nLife is full of possibilities today. Embrace the challenges ahead with confidence and enthusiasm.",
                    "Hi there, {name}! 🌟\n\nMay this day bring you joy, success, and everything you've been hoping for. You've got this!",
                    "Welcome, {name}! 🌟\n\nAnother amazing day awaits you. Trust in your abilities and make the most of every opportunity.",
                    "Hey {name}! 🌟\n\nYou are capable of achieving great things today. Believe in yourself and let your potential shine!"
                ],
                "time_greetings": {
                    "morning": "Good Morning",
                    "afternoon": "Good Afternoon",
                    "evening": "Good Evening"
                },
                "warning": "Please enter your name and language!",
                "invalid_language": "Invalid language. Using English as default."
            },
            "spanish": {
                "title": "¡Bienvenido al Agente de Saludos!",
                "name_prompt": "Ingresa tu nombre:",
                "language_prompt": "Ingresa el idioma (english, spanish, french, german, italian, portuguese, chinese, japanese, korean, hindi):",
                "greeting_button": "¡Obtener Saludo!",
                "greetings": [
                    "¡Hola, {name}! 🌟\n\n¡Espero que estés teniendo un día fantástico! Recuerda que cada momento es una nueva oportunidad para brillar e influir positivamente.",
                    "¡Saludos, {name}! 🌟\n\nLa vida está llena de posibilidades hoy. Acepta los desafíos con confianza y entusiasmo.",
                    "¡Hola, {name}! 🌟\n\nQue este día te traiga alegría, éxito y todo lo que has estado deseando. ¡Tú puedes lograrlo!",
                    "¡Bienvenido, {name}! 🌟\n\nUn nuevo día increíble te espera. Confía en tus habilidades y aprovecha cada oportunidad.",
                    "¡Oye {name}! 🌟\n\nEres capaz de lograr grandes cosas hoy. Cree en ti mismo y deja que tu potencial brille."
                ],
                "time_greetings": {
                    "morning": "Buenos Días",
                    "afternoon": "Buenas Tardes",
                    "evening": "Buenas Noches"
                },
                "warning": "¡Por favor ingresa tu nombre y idioma!",
                "invalid_language": "Idioma inválido. Usando español como predeterminado."
            },
            "french": {
                "title": "Bienvenue sur Greeting Agent !",
                "name_prompt": "Entrez votre nom :",
                "language_prompt": "Entrez la langue (english, spanish, french, german, italian, portuguese, chinese, japanese, korean, hindi):",
                "greeting_button": "Obtenir le message !",
                "greetings": [
                    "Bonjour, {name} ! 🌟\n\nJ'espère que vous passez une journée fantastique ! Souvenez-vous que chaque moment est une nouvelle opportunité de briller et de faire la différence.",
                    "Salutations, {name} ! 🌟\n\nLa vie regorge de possibilités aujourd'hui. Affrontez les défis avec confiance et enthousiasme.",
                    "Hé là, {name} ! 🌟\n\nQue cette journée vous apporte joie, succès et tout ce que vous espériez. Vous pouvez le faire !",
                    "Bienvenue, {name} ! 🌟\n\nUne autre journée incroyable vous attend. Faites confiance à vos capacités et profitez de chaque opportunité.",
                    "Hé {name} ! 🌟\n\nVous êtes capable d'accomplir de grandes choses aujourd'hui. Croyez en vous et laissez votre potentiel briller !"
                ],
                "time_greetings": {
                    "morning": "Bonjour",
                    "afternoon": "Bon Après-midi",
                    "evening": "Bonsoir"
                },
                "warning": "Veuillez entrer votre nom et votre langue !",
                "invalid_language": "Langue invalide. Utilisation du français par défaut."
            },
            "german": {
                "title": "Willkommen beim Greeting Agent!",
                "name_prompt": "Geben Sie Ihren Namen ein:",
                "language_prompt": "Geben Sie die Sprache ein (english, spanish, french, german, italian, portuguese, chinese, japanese, korean, hindi):",
                "greeting_button": "Grüßen lassen!",
                "greetings": [
                    "Hallo, {name}! 🌟\n\nIch hoffe, Sie haben einen wunderbaren Tag! Denken Sie daran, dass jeder Moment eine neue Gelegenheit ist, zu glänzen und etwas zu bewirken.",
                    "Grüße, {name}! 🌟\n\nDas Leben ist heute voller Möglichkeiten. Meistern Sie die Herausforderungen mit Vertrauen und Begeisterung.",
                    "Hallo, {name}! 🌟\n\nMöge dieser Tag Ihnen Freude, Erfolg und alles bringen, worauf Sie gehofft haben. Du schaffst das!",
                    "Willkommen, {name}! 🌟\n\nEin weiterer toller Tag erwartet Sie. Vertrauen Sie auf Ihre Fähigkeiten und nutzen Sie jede Gelegenheit.",
                    "Hey {name}! 🌟\n\nSie sind heute zu Großem fähig. Glauben Sie an sich und lassen Sie Ihr Potenzial erstrahlen!"
                ],
                "time_greetings": {
                    "morning": "Guten Morgen",
                    "afternoon": "Guten Tag",
                    "evening": "Guten Abend"
                },
                "warning": "Bitte geben Sie Ihren Namen und Ihre Sprache ein!",
                "invalid_language": "Ungültige Sprache. Standardmäßig wird Deutsch verwendet."
            },
            "italian": {
                "title": "Benvenuto su Greeting Agent!",
                "name_prompt": "Inserisci il tuo nome:",
                "language_prompt": "Inserisci la lingua (english, spanish, french, german, italian, portuguese, chinese, japanese, korean, hindi):",
                "greeting_button": "Ricevi il saluto!",
                "greetings": [
                    "Ciao, {name}! 🌟\n\nSpero che tu stia trascorrendo una giornata fantastica! Ricorda che ogni momento è una nuova opportunità per brillare e fare la differenza.",
                    "Saluti, {name}! 🌟\n\nLa vita oggi è piena di possibilità. Affronta le sfide con fiducia ed entusiasmo.",
                    "Ehi qui, {name}! 🌟\n\nChe questa giornata ti porti gioia, successo e tutto ciò che speravi. Ce la puoi fare!",
                    "Benvenuto, {name}! 🌟\n\nTi aspetta un'altra giornata incredibile. Fidati delle tue capacità e approfitta di ogni opportunità.",
                    "Hey {name}! 🌟\n\nSei in grado di raggiungere grandi risultati oggi. Credi in te stesso e lascia che il tuo potenziale risplenda!"
                ],
                "time_greetings": {
                    "morning": "Buongiorno",
                    "afternoon": "Buon Pomeriggio",
                    "evening": "Buonasera"
                },
                "warning": "Per favore inserisci il tuo nome e la lingua!",
                "invalid_language": "Lingua non valida. Utilizzo l'italiano come predefinito."
            },
            "portuguese": {
                "title": "Bem-vindo ao Greeting Agent!",
                "name_prompt": "Digite seu nome:",
                "language_prompt": "Digite o idioma (english, spanish, french, german, italian, portuguese, chinese, japanese, korean, hindi):",
                "greeting_button": "Receber saudação!",
                "greetings": [
                    "Olá, {name}! 🌟\n\nEspero que você esteja tendo um dia fantástico! Lembre-se de que cada momento é uma nova oportunidade para brilhar e fazer a diferença.",
                    "Saudações, {name}! 🌟\n\nA vida está cheia de possibilidades hoje. Enfrente os desafios com confiança e entusiasmo.",
                    "Oi, {name}! 🌟\n\nQue este dia lhe traga alegria, sucesso e tudo pelo que você esperava. Você consegue!",
                    "Bem-vindo, {name}! 🌟\n\nOutro dia incrível o aguarda. Confie em suas habilidades e aproveite todas as oportunidades.",
                    "Ei {name}! 🌟\n\nVocê é capaz de alcançar coisas grandiosas hoje. Acredite em si mesmo e deixe seu potencial brilhar!"
                ],
                "time_greetings": {
                    "morning": "Bom Dia",
                    "afternoon": "Boa Tarde",
                    "evening": "Boa Noite"
                },
                "warning": "Por favor, digite seu nome e idioma!",
                "invalid_language": "Idioma inválido. Usando português como padrão."
            },
            "chinese": {
                "title": "欢迎使用问候代理！",
                "name_prompt": "输入您的姓名：",
                "language_prompt": "输入语言（english, spanish, french, german, italian, portuguese, chinese, japanese, korean, hindi）：",
                "greeting_button": "获取问候！",
                "greetings": [
                    "你好，{name}！🌟\n\n希望您度过美妙的一天！记住，每一刻都是闪耀和改变世界的新机会。",
                    "问候，{name}！🌟\n\n今天生活充满无限可能。以自信和热情迎接挑战吧。",
                    "您好，{name}！🌟\n\n愿这一天为您带来欢乐、成功和所有期待的事物。您可以做到的！",
                    "欢迎，{name}！🌟\n\n又一个精彩的一天在等待着您。相信自己的能力，充分利用每一个机会。",
                    "嘿{name}！🌟\n\n您今天有能力成就伟大的事情。相信自己，让您的潜力闪耀吧！"
                ],
                "time_greetings": {
                    "morning": "早上好",
                    "afternoon": "下午好",
                    "evening": "晚上好"
                },
                "warning": "请输入您的姓名和语言！",
                "invalid_language": "无效语言。默认使用中文。"
            },
            "japanese": {
                "title": "グリーティングエージェントへようこそ！",
                "name_prompt": "あなたの名前を入力してください：",
                "language_prompt": "言語を入力してください（english, spanish, french, german, italian, portuguese, chinese, japanese, korean, hindi）：",
                "greeting_button": "挨拶を取得！",
                "greetings": [
                    "こんにちは、{name}さん！🌟\n\n素晴らしい一日をお過ごしくださいね！どの瞬間も輝き、違いを生む新しい機会です。",
                    "挨拶、{name}さん！🌟\n\n今日は可能性に満ちています。自信と情熱を持って課題に取り組んでください。",
                    "やあ、{name}さん！🌟\n\nこの日が喜び、成功、そして期待するすべてをもたらすことを願っています。あなたならできます！",
                    "ようこそ、{name}さん！🌟\n\nまた素晴らしい一日があなたを待っています。自分の能力を信じて、すべての機会を活かしてください。",
                    "へい{name}さん！🌟\n\n今日は偉大なことを成し遂げる能力があります。自分を信じて、あなたの可能性を輝かせてください！"
                ],
                "time_greetings": {
                    "morning": "おはようございます",
                    "afternoon": "こんにちは",
                    "evening": "こんばんは"
                },
                "warning": "名前と言語を入力してください！",
                "invalid_language": "無効な言語です。デフォルトで日本語を使用します。"
            },
            "korean": {
                "title": "그리팅 에이전트에 오신 것을 환영합니다!",
                "name_prompt": "당신의 이름을 입력하세요:",
                "language_prompt": "언어를 입력하세요 (english, spanish, french, german, italian, portuguese, chinese, japanese, korean, hindi):",
                "greeting_button": "인사말 받기!",
                "greetings": [
                    "안녕하세요, {name}님! 🌟\n\n환상적인 하루를 보내시길 바랍니다! 모든 순간이 빛나고 차이를 만들 수 있는 새로운 기회입니다.",
                    "인사, {name}님! 🌟\n\n오늘은 가능성으로 가득 차 있습니다. 자신감과 열정으로 도전에 임하십시오.",
                    "안녕하세요, {name}님! 🌟\n\n이 시간이 기쁨, 성공, 그리고 기대한 모든 것을 가져다 주기를 바랍니다. 당신이라면 해낼 수 있습니다!",
                    "환영합니다, {name}님! 🌟\n\n또 다른 놀라운 하루가 당신을 기다리고 있습니다. 자신의 능력을 믿고 모든 기회를 최대한 활용하십시오.",
                    "헤이 {name}님! 🌟\n\n오늘 위대한 일을 해낼 수 있는 능력이 있습니다. 자신을 믿고 잠재력을 빛내세요!"
                ],
                "time_greetings": {
                    "morning": "좋은 아침",
                    "afternoon": "좋은 오후",
                    "evening": "좋은 저녁"
                },
                "warning": "이름과 언어를 입력해주세요!",
                "invalid_language": "유효하지 않은 언어입니다. 기본적으로 한국어를 사용합니다."
            },
            "hindi": {
                "title": "ग्रीटिंग एजेंट में आपका स्वागत है!",
                "name_prompt": "अपना नाम दर्ज करें:",
                "language_prompt": "भाषा दर्ज करें (english, spanish, french, german, italian, portuguese, chinese, japanese, korean, hindi):",
                "greeting_button": "शुभकामना प्राप्त करें!",
                "greetings": [
                    "नमस्कार, {name}! 🌟\n\nआशा है कि आप एक शानदार दिन बिता रहे हैं! याद रखें कि हर पल चमकने और अंतर लाने का एक नया अवसर है।",
                    "अभिवादन, {name}! 🌟\n\nआज जीवन कई संभावनाओं से भरा है। आत्मविश्वास और उत्साह के साथ चुनौतियों का सामना करें।",
                    "हैलो, {name}! 🌟\n\nआशा करता हूं कि यह दिन आपको खुशी, सफलता और जो चाहते हैं वो सब दे। आप इसे कर सकते हैं!",
                    "स्वागत, {name}! 🌟\n\nएक और शानदार दिन आपकी प्रतीक्षा कर रहा है। अपनी क्षमता पर भरोसा करें और हर अवसर का लाभ उठाएं।",
                    "हे {name}! 🌟\n\nआप आज महान कार्य करने में सक्षम हैं। खुद पर विश्वास करें और अपनी क्षमता को चमकने दें!"
                ],
                "time_greetings": {
                    "morning": "सुप्रभात",
                    "afternoon": "शुभ अपराह्न",
                    "evening": "शुभ संध्या"
                },
                "warning": "कृपया अपना नाम और भाषा दर्ज करें!",
                "invalid_language": "अमान्य भाषा। डिफ़ॉल्ट रूप से हिंदी का उपयोग किया जा रहा है।"
            }
        }

        # Main frame with random background color
        self.main_frame = tk.Frame(root, bg=self.random_color())
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Title label
        self.title_label = tk.Label(
            self.main_frame,
            text="Welcome to Greeting Agent!",
            font=("Arial", 18, "bold"),
            fg="white",
            bg=self.random_color()
        )
        self.title_label.pack(pady=10)

        # Language entry
        self.language_label = tk.Label(
            self.main_frame,
            text="Enter language (english, spanish, french, german, italian, portuguese, chinese, japanese, korean, hindi):",
            font=("Arial", 10),
            fg="white",
            bg=self.random_color()
        )
        self.language_label.pack(pady=5)

        self.language_entry = tk.Entry(self.main_frame, font=("Arial", 10), width=50)
        self.language_entry.pack(pady=5)

        # Name entry
        self.name_label = tk.Label(
            self.main_frame,
            text="Enter your name:",
            font=("Arial", 12),
            fg="white",
            bg=self.random_color()
        )
        self.name_label.pack(pady=5)

        self.name_entry = tk.Entry(self.main_frame, font=("Arial", 12), width=30)
        self.name_entry.pack(pady=5)

        # Greeting button
        self.greet_button = tk.Button(
            self.main_frame,
            text="Get Greeting!",
            command=self.show_greeting,
            font=("Arial", 12, "bold"),
            bg="#85C1E9",
            fg="white",
            relief=tk.RAISED,
            bd=3
        )
        self.greet_button.pack(pady=15)

        # Greeting display area
        self.greeting_display = tk.Text(
            self.main_frame,
            height=10,
            width=60,
            font=("Arial", 11),
            wrap=tk.WORD,
            bg="white",
            fg="black"
        )
        self.greeting_display.pack(pady=15, fill=tk.BOTH, expand=True)

        # Change colors button
        self.color_button = tk.Button(
            self.main_frame,
            text="Change Colors",
            command=self.change_colors,
            font=("Arial", 10),
            bg="#BB8FCE",
            fg="white"
        )
        self.color_button.pack(pady=10)

        # Current time display
        self.time_label = tk.Label(
            self.main_frame,
            text="",
            font=("Arial", 10, "italic"),
            fg="white",
            bg=self.random_color()
        )
        self.time_label.pack(pady=5)

        self.update_time()

    def random_color(self):
        """Return a random color from the color palette"""
        return random.choice(self.colors)

    def change_colors(self):
        """Change the colors of the interface"""
        self.main_frame.config(bg=self.random_color())
        self.title_label.config(bg=self.random_color())
        self.name_label.config(bg=self.random_color())
        self.language_label.config(bg=self.random_color())
        self.time_label.config(bg=self.random_color())

        # Change button colors too
        self.greet_button.config(bg=self.random_color())
        self.color_button.config(bg=self.random_color())

    def update_time(self):
        """Update the time display"""
        current_time = datetime.now().strftime("%H:%M:%S")
        self.time_label.config(text=f"Current Time: {current_time}")
        self.root.after(1000, self.update_time)  # Update every second

    def show_greeting(self):
        """Display a personalized greeting in the selected language"""
        name = self.name_entry.get().strip()
        language = self.language_entry.get().strip().lower()

        if not name or not language:
            messagebox.showwarning("Warning", "Please enter your name and language!")
            return

        # Get the language-specific content
        lang_data = self.greetings.get(language, self.greetings["english"])

        if language not in self.greetings:
            messagebox.showinfo("Info", "Invalid language. Using English as default.")
            lang_data = self.greetings["english"]

        # Update title and labels to the selected language
        self.title_label.config(text=lang_data["title"])

        # Clear previous greeting
        self.greeting_display.delete(1.0, tk.END)

        # Different greetings based on time of day
        hour = datetime.now().hour
        if hour < 12:
            time_greeting = lang_data["time_greetings"]["morning"]
            emoji = "🌅"
        elif hour < 17:
            time_greeting = lang_data["time_greetings"]["afternoon"]
            emoji = "☀️"
        else:
            time_greeting = lang_data["time_greetings"]["evening"]
            emoji = "🌙"

        # Random greeting message in the selected language
        import random
        selected_greeting = random.choice(lang_data["greetings"]).format(name=name)
        full_greeting = f"{time_greeting}, {name}! {emoji}\n\n{selected_greeting}"

        self.greeting_display.insert(tk.END, full_greeting)

        # Change colors when showing greeting
        self.change_colors()

def main():
    root = tk.Tk()
    app = GreetingAgent(root)
    root.mainloop()

if __name__ == "__main__":
    main()