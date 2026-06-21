import customtkinter as ctk
import tkinter as tk

# Configurar apariencia por defecto de CustomTkinter
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class BlackjackManualApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Blackjack Strategy Assistant")
        self.geometry("500x700")
        self.attributes('-topmost', True) # Mantener visible sobre el casino

        # --- ESTRATEGIA BÁSICA ---
        # H = Pedir (Hit), S = Plantarse (Stand), D = Doblar (Double), P = Separar (Split)
        # Columnas del Crupier: 2, 3, 4, 5, 6, 7, 8, 9, 10, A
        self.hard_strategy = {
            5:  ['H','H','H','H','H','H','H','H','H','H'],
            6:  ['H','H','H','H','H','H','H','H','H','H'],
            7:  ['H','H','H','H','H','H','H','H','H','H'],
            8:  ['H','H','H','H','H','H','H','H','H','H'],
            9:  ['H','D','D','D','D','H','H','H','H','H'],
            10: ['D','D','D','D','D','D','D','D','H','H'],
            11: ['D','D','D','D','D','D','D','D','D','H'],
            12: ['H','H','S','S','S','H','H','H','H','H'],
            13: ['S','S','S','S','S','H','H','H','H','H'],
            14: ['S','S','S','S','S','H','H','H','H','H'],
            15: ['S','S','S','S','S','H','H','H','H','H'],
            16: ['S','S','S','S','S','H','H','H','H','H'],
            17: ['S','S','S','S','S','S','S','S','S','S'],
        }
        
        self.soft_strategy = {
            13: ['H','H','H','D','D','H','H','H','H','H'], # A,2
            14: ['H','H','H','D','D','H','H','H','H','H'], # A,3
            15: ['H','H','D','D','D','H','H','H','H','H'], # A,4
            16: ['H','H','D','D','D','H','H','H','H','H'], # A,5
            17: ['H','D','D','D','D','H','H','H','H','H'], # A,6
            18: ['S','D','D','D','D','S','S','H','H','H'], # A,7
            19: ['S','S','S','S','S','S','S','S','S','S'], # A,8
        }
        
        self.pair_strategy = {
            2: ['P','P','P','P','P','P','H','H','H','H'],
            3: ['P','P','P','P','P','P','H','H','H','H'],
            4: ['H','H','H','P','P','H','H','H','H','H'],
            5: ['D','D','D','D','D','D','D','D','H','H'], # 5,5 se juega como 10 Hard
            6: ['P','P','P','P','P','H','H','H','H','H'],
            7: ['P','P','P','P','P','P','H','H','H','H'],
            8: ['P','P','P','P','P','P','P','P','P','P'],
            9: ['P','P','P','P','P','S','P','P','S','S'],
            10:['S','S','S','S','S','S','S','S','S','S'],
            11:['P','P','P','P','P','P','P','P','P','P'],
        }

        # --- ESTADO DEL JUEGO ---
        self.decks = 6
        self.total_cards = self.decks * 52
        self.cards_played = 0
        self.running_count = 0
        
        # Mano actual
        self.dealer_card = None
        self.player_cards = []
        
        # Flujo de destino de cartas: 'dealer', 'player', 'count_only'
        self.current_target = 'dealer' 

        self.setup_ui()
        self.update_stats_ui()

    def setup_ui(self):
        # 1. Panel de Recomendación (Gigante)
        self.advice_frame = ctk.CTkFrame(self, fg_color="#2b2b2b", corner_radius=15)
        self.advice_frame.pack(fill='x', padx=20, pady=20)
        
        self.advice_label = ctk.CTkLabel(self.advice_frame, text="ESPERANDO CARTAS...", font=ctk.CTkFont(size=28, weight="bold"), text_color="white")
        self.advice_label.pack(pady=30)

        # 2. Panel de la Mesa Actual
        table_frame = ctk.CTkFrame(self)
        table_frame.pack(fill='x', padx=20, pady=10)
        
        self.dealer_label = ctk.CTkLabel(table_frame, text="Carta Crupier: [ ? ]", font=ctk.CTkFont(size=18))
        self.dealer_label.pack(pady=10)
        
        self.player_label = ctk.CTkLabel(table_frame, text="Mis Cartas: [ ]", font=ctk.CTkFont(size=18))
        self.player_label.pack(pady=10)
        
        ctk.CTkButton(table_frame, text="Limpiar Mesa (Nueva Mano)", command=self.clear_table, fg_color="#cc8800", hover_color="#aa6600").pack(pady=10)

        # 3. Selector de Destino
        target_frame = ctk.CTkFrame(self)
        target_frame.pack(fill='x', padx=20, pady=10)
        
        self.target_var = ctk.StringVar(value="dealer")
        
        self.rb_dealer = ctk.CTkRadioButton(target_frame, text="Para Crupier", variable=self.target_var, value="dealer", font=ctk.CTkFont(size=14, weight="bold"))
        self.rb_dealer.grid(row=0, column=0, padx=10, pady=10)
        
        self.rb_player = ctk.CTkRadioButton(target_frame, text="Para Mí", variable=self.target_var, value="player", font=ctk.CTkFont(size=14, weight="bold"))
        self.rb_player.grid(row=0, column=1, padx=10, pady=10)
        
        self.rb_count = ctk.CTkRadioButton(target_frame, text="Solo Contar (Resto de la mesa)", variable=self.target_var, value="count_only", font=ctk.CTkFont(size=14))
        self.rb_count.grid(row=0, column=2, padx=10, pady=10)

        # 4. Teclado de Cartas
        kb_frame = ctk.CTkFrame(self, fg_color="transparent")
        kb_frame.pack(pady=10)
        
        cards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
        
        row, col = 0, 0
        for card in cards:
            btn = ctk.CTkButton(kb_frame, text=card, font=ctk.CTkFont(size=20, weight="bold"), width=60, height=60, 
                                command=lambda c=card: self.on_card_clicked(c))
            btn.grid(row=row, column=col, padx=5, pady=5)
            col += 1
            if col > 6:
                col = 0
                row += 1

        # 5. Estadísticas de Conteo Hi-Lo
        stats_frame = ctk.CTkFrame(self)
        stats_frame.pack(fill='x', padx=20, pady=20)
        
        self.rc_label = ctk.CTkLabel(stats_frame, text="Conteo Actual (RC): 0", font=ctk.CTkFont(size=16))
        self.rc_label.pack(pady=5)
        
        self.tc_label = ctk.CTkLabel(stats_frame, text="Ventaja Jugador (True Count): 0.00", font=ctk.CTkFont(size=18, weight="bold"), text_color="#00FF00")
        self.tc_label.pack(pady=5)
        
        ctk.CTkButton(stats_frame, text="Reiniciar Zapato (6 Mazos)", command=self.reset_shoe, fg_color="gray").pack(pady=10)

    def on_card_clicked(self, card_str):
        # 1. Actualizar Conteo Hi-Lo SIEMPRE
        self.cards_played += 1
        if card_str in ['10', 'J', 'Q', 'K', 'A']:
            self.running_count -= 1
        elif card_str in ['2', '3', '4', '5', '6']:
            self.running_count += 1
            
        self.update_stats_ui()

        # 2. Asignar a la mesa
        target = self.target_var.get()
        if target == 'dealer':
            self.dealer_card = card_str
            self.dealer_label.configure(text=f"Carta Crupier: [ {card_str} ]")
            # Auto-avanzar al jugador
            self.target_var.set("player")
        elif target == 'player':
            self.player_cards.append(card_str)
            cards_display = " ] [ ".join(self.player_cards)
            self.player_label.configure(text=f"Mis Cartas: [ {cards_display} ]")
            
            # Si el jugador ya tiene 2 o más cartas y el crupier tiene la suya, calcular estrategia y pasar a modo contar
            if len(self.player_cards) >= 2 and self.dealer_card is not None:
                self.target_var.set("count_only")
        
        # 3. Calcular recomendación
        self.update_advice()

    def update_advice(self):
        if not self.dealer_card or len(self.player_cards) < 2:
            self.advice_label.configure(text="ESPERANDO CARTAS...", text_color="white", fg_color="transparent")
            self.advice_frame.configure(fg_color="#2b2b2b")
            return

        # Calcular valor del Crupier (2 a 11)
        dealer_val = 11 if self.dealer_card == 'A' else (10 if self.dealer_card in ['J','Q','K'] else int(self.dealer_card))
        dealer_idx = dealer_val - 2

        # Calcular valor del Jugador
        total, is_soft, is_pair, pair_val = self.get_player_hand_info()

        if total > 21:
            self.show_advice("¡TE PASASTE! (Bust)", "#FF0000") # Rojo
            return
        if total == 21 and len(self.player_cards) == 2:
            self.show_advice("¡BLACKJACK!", "#FFD700") # Dorado
            return
        if total == 21:
            self.show_advice("¡PLÁNTATE! (21)", "#00FF00")
            return

        # Lógica de Estrategia
        action = 'S' # Por defecto plantarse si no está en la tabla (ej. Hard 18+)
        
        if is_pair and len(self.player_cards) == 2:
            action = self.pair_strategy[pair_val][dealer_idx]
        elif is_soft and total <= 19:
            action = self.soft_strategy[total][dealer_idx]
        elif not is_soft and total <= 17:
            # Los totales de 18+ Hard siempre son Stand
            action = self.hard_strategy.get(total, ['S']*10)[dealer_idx]

        # Ajuste de Doblar si tenemos más de 2 cartas (No se puede doblar)
        if action == 'D' and len(self.player_cards) > 2:
            if is_soft and total == 18:
                action = 'S' # Soft 18 no se puede doblar -> Plantarse
            else:
                action = 'H' # Cualquier otra cosa que era doblar -> Pedir

        # Mostrar Acción Visual
        if action == 'H':
            self.show_advice("PIDE OTRA CARTA", "#1f538d") # Azul
        elif action == 'S':
            self.show_advice("¡PLÁNTATE!", "#00FF00") # Verde
        elif action == 'D':
            self.show_advice("¡DOBLA LA APUESTA!", "#FFD700") # Dorado
        elif action == 'P':
            self.show_advice("¡SEPARA (Split)!", "#FF00FF") # Magenta

    def show_advice(self, text, color):
        self.advice_label.configure(text=text, text_color=color)
        self.advice_frame.configure(fg_color="#1a1a1a")

    def get_player_hand_info(self):
        total = 0
        aces = 0
        for c in self.player_cards:
            if c == 'A':
                aces += 1
                total += 11
            elif c in ['J', 'Q', 'K']:
                total += 10
            else:
                total += int(c)
        
        while total > 21 and aces > 0:
            total -= 10
            aces -= 1
            
        is_soft = (aces > 0 and total <= 21)
        
        is_pair = False
        pair_val = 0
        if len(self.player_cards) == 2:
            c1, c2 = self.player_cards[0], self.player_cards[1]
            # Consideramos par si son idénticos o si ambos valen 10 (algunas estrategias permiten separar 10s, aunque nunca se recomienda)
            # En la estrategia básica estricta, solo separamos pares literales.
            if c1 == c2 or (c1 in ['10','J','Q','K'] and c2 in ['10','J','Q','K']):
                is_pair = True
                pair_val = 11 if c1 == 'A' else (10 if c1 in ['J','Q','K'] else int(c1))

        return total, is_soft, is_pair, pair_val

    def clear_table(self):
        self.dealer_card = None
        self.player_cards = []
        self.dealer_label.configure(text="Carta Crupier: [ ? ]")
        self.player_label.configure(text="Mis Cartas: [ ]")
        self.advice_label.configure(text="ESPERANDO CARTAS...", text_color="white")
        self.advice_frame.configure(fg_color="#2b2b2b")
        self.target_var.set("dealer") # Volver a pedir la del crupier primero

    def reset_shoe(self):
        self.cards_played = 0
        self.running_count = 0
        self.clear_table()
        self.update_stats_ui()

    def update_stats_ui(self):
        cards_left = self.total_cards - self.cards_played
        if cards_left <= 0: return
            
        decks_left = max(cards_left / 52.0, 0.5)
        true_count = self.running_count / decks_left

        self.rc_label.configure(text=f"Conteo Actual (RC): {self.running_count}")
        
        tc_color = "#00FF00" if true_count >= 1 else ("#FF0000" if true_count <= -1 else "white")
        self.tc_label.configure(text=f"Ventaja Jugador (True Count): {true_count:.2f}", text_color=tc_color)

if __name__ == "__main__":
    app = BlackjackManualApp()
    app.mainloop()
