import tkinter as tk
import pygame

# Configurações do jogo
WIDTH, HEIGHT = 600, 400
BALL_SPEED_X, BALL_SPEED_Y = 4, 4
PADDLE_SPEED = 20

class PingPong:
    def __init__(self, root):
        self.root = root
        self.root.title("Ping Pong")
        
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
        self.canvas.pack()
        
        self.ball = self.canvas.create_oval(WIDTH//2 - 10, HEIGHT//2 - 10, WIDTH//2 + 10, HEIGHT//2 + 10, fill="white")
        self.paddle_left = self.canvas.create_rectangle(10, HEIGHT//2 - 40, 20, HEIGHT//2 + 40, fill="white")
        self.paddle_right = self.canvas.create_rectangle(WIDTH - 20, HEIGHT//2 - 40, WIDTH - 10, HEIGHT//2 + 40, fill="white")
        
        self.ball_dx, self.ball_dy = BALL_SPEED_X, BALL_SPEED_Y
        self.score_left, self.score_right = 0, 0
        self.score_text = self.canvas.create_text(WIDTH//2, 20, text="0 - 0", fill="white", font=("Arial", 20))
        
        self.root.bind("<w>", self.move_paddle_left_up)
        self.root.bind("<s>", self.move_paddle_left_down)
        self.root.bind("<Up>", self.move_paddle_right_up)
        self.root.bind("<Down>", self.move_paddle_right_down)
        
        self.update_game()
    
    def move_paddle_left_up(self, event):
        self.canvas.move(self.paddle_left, 0, -PADDLE_SPEED)
    
    def move_paddle_left_down(self, event):
        self.canvas.move(self.paddle_left, 0, PADDLE_SPEED)
    
    def move_paddle_right_up(self, event):
        self.canvas.move(self.paddle_right, 0, -PADDLE_SPEED)
    
    def move_paddle_right_down(self, event):
        self.canvas.move(self.paddle_right, 0, PADDLE_SPEED)
    
    def update_game(self):
        self.canvas.move(self.ball, self.ball_dx, self.ball_dy)
        x1, y1, x2, y2 = self.canvas.coords(self.ball)
        
        if y1 <= 0 or y2 >= HEIGHT:
            self.ball_dy = -self.ball_dy
        
        paddle_left_coords = self.canvas.coords(self.paddle_left)
        paddle_right_coords = self.canvas.coords(self.paddle_right)
        
        if x1 <= 20 and paddle_left_coords[1] < y2 and paddle_left_coords[3] > y1:
            self.ball_dx = -self.ball_dx
        if x2 >= WIDTH - 20 and paddle_right_coords[1] < y2 and paddle_right_coords[3] > y1:
            self.ball_dx = -self.ball_dx
        
        if x1 <= 0:
            self.score_right += 1
            self.reset_ball()
        elif x2 >= WIDTH:
            self.score_left += 1
            self.reset_ball()
        
        self.canvas.itemconfig(self.score_text, text=f"{self.score_left} - {self.score_right}")
        self.root.after(30, self.update_game)
    
    def reset_ball(self):
        self.canvas.coords(self.ball, WIDTH//2 - 10, HEIGHT//2 - 10, WIDTH//2 + 10, HEIGHT//2 + 10)
        self.ball_dx = -self.ball_dx
        self.ball_dy = BALL_SPEED_Y

if __name__ == "__main__":
    root = tk.Tk()
    game = PingPong(root)
    root.mainloop()
