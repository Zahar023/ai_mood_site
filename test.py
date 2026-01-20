import turtle
import random

# ==================== БАЗОВЫЙ КОД УРОКА ====================
class GameObject(turtle.Turtle):
    def __init__(self, shape, color, x, y):
        super().__init__(shape=shape)
        self.color(color)
        self.penup()
        self.goto(x, y)
        self.speed(0)

class Ship(GameObject):
    def __init__(self):
        super().__init__("triangle", "cyan", 0, -250)
        self.setheading(90)
        self.bullets = []

    def move_left(self):
        x = self.xcor() - 20
        if x > -380:
            self.setx(x)

    def move_right(self):
        x = self.xcor() + 20
        if x < 380:
            self.setx(x)

    def shoot(self):
        if len(self.bullets) < 3:
            bullet = Bullet(self.xcor(), self.ycor() + 20)
            self.bullets.append(bullet)

class Enemy(GameObject):
    def __init__(self):
        x = random.randint(-350, 350)
        super().__init__("circle", "red", x, 250)
        self.speed = random.uniform(1, 3)

    def move(self):
        self.sety(self.ycor() - self.speed)
        return self.ycor() < -280

class Bullet(turtle.Turtle):
    def __init__(self, x, y):
        super().__init__(shape="square")
        self.color("yellow")
        self.penup()
        self.goto(x, y)
        self.shapesize(stretch_wid=0.2, stretch_len=0.5)
        self.speed = 10

    def move(self):
        self.sety(self.ycor() + self.speed)
        return self.ycor() > 280

# ==================== УРОВЕНЬ 1: ИГРА СО СЧЁТОМ ====================
class GameLevel1:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.setup(800, 600)
        self.screen.title("Космический защитник - Уровень 1 (со счётом)")
        self.screen.bgcolor("black")
        self.screen.tracer(0)
        
        self.player = Ship()
        self.enemies = []
        self.score = 0
        
        # Создаём черепашку для отображения счёта
        self.score_display = turtle.Turtle()
        self.score_display.hideturtle()
        self.score_display.color("white")
        self.score_display.penup()
        self.score_display.goto(-380, 260)
        
        self.setup_controls()
        self.create_enemies()
        self.update_score_display()  # Показываем начальный счёт
        
    def setup_controls(self):
        self.screen.listen()
        self.screen.onkey(self.player.move_left, "Left")
        self.screen.onkey(self.player.move_right, "Right")
        self.screen.onkey(self.player.shoot, "space")
        self.screen.onkey(self.screen.bye, "Escape")  # Выход по ESC
        
    def create_enemies(self):
        for _ in range(5):
            self.enemies.append(Enemy())
    
    def update_score_display(self):
        """Обновляет отображение счёта на экране"""
        self.score_display.clear()
        self.score_display.write(f"Счёт: {self.score}", 
                                font=("Arial", 16, "normal"))
    
    def check_collisions(self):
        """Проверка столкновений пуль с врагами"""
        for bullet in self.player.bullets[:]:
            for enemy in self.enemies[:]:
                if bullet.distance(enemy) < 20:
                    # Столкновение!
                    bullet.hideturtle()
                    enemy.hideturtle()
                    self.player.bullets.remove(bullet)
                    self.enemies.remove(enemy)
                    
                    # Увеличиваем счёт
                    self.score += 10
                    self.update_score_display()  # Обновляем счёт на экране
                    
                    # Создаём нового врага
                    self.enemies.append(Enemy())
                    break
    
    def update(self):
        """Основной игровой цикл"""
        # Движение пуль
        for bullet in self.player.bullets[:]:
            if bullet.move():  # Если пуля улетела за экран
                bullet.hideturtle()
                self.player.bullets.remove(bullet)
        
        # Движение врагов
        for enemy in self.enemies:
            if enemy.move():  # Если враг достиг низа
                print("Игра окончена! Враг прорвался.")
                self.show_game_over()
                return
        
        # Проверка столкновений
        self.check_collisions()
        
        # Обновление экрана
        self.screen.update()
        
        # Следующий кадр через 30 мс
        self.screen.ontimer(self.update, 30)
    
    def show_game_over(self):
        """Показывает сообщение об окончании игры"""
        game_over = turtle.Turtle()
        game_over.hideturtle()
        game_over.color("red")
        game_over.penup()
        game_over.goto(0, 0)
        game_over.write("ИГРА ОКОНЧЕНА\nВраг прорвался!", 
                       align="center", font=("Arial", 24, "bold"))
        
    def run(self):
        """Запуск игры"""
        self.update()
        turtle.done()

# ==================== УРОВЕНЬ 2: ИГРА С ЖИЗНЯМИ ====================
class GameLevel2(GameLevel1):
    def __init__(self):
        super().__init__()
        self.screen.title("Космический защитник - Уровень 2 (с жизнями)")
        
        self.lives = 3  # Начинаем с 3 жизней
        
        # Создаём черепашку для отображения жизней
        self.lives_display = turtle.Turtle()
        self.lives_display.hideturtle()
        self.lives_display.color("white")
        self.lives_display.penup()
        self.lives_display.goto(-380, 230)  # Под счётом
        
        self.update_lives_display()
    
    def update_lives_display(self):
        """Обновляет отображение жизней на экране"""
        self.lives_display.clear()
        
        # Создаём красивое отображение жизней
        hearts = "♥" * self.lives
        self.lives_display.write(f"Жизни: {hearts} ({self.lives})", 
                                font=("Arial", 16, "normal"))
    
    def check_collisions(self):
        """Проверка всех столкновений (пули-враги и враги-игрок)"""
        # Проверяем столкновения пуль с врагами (как в Level 1)
        for bullet in self.player.bullets[:]:
            for enemy in self.enemies[:]:
                if bullet.distance(enemy) < 20:
                    bullet.hideturtle()
                    enemy.hideturtle()
                    self.player.bullets.remove(bullet)
                    self.enemies.remove(enemy)
                    
                    self.score += 10
                    self.update_score_display()
                    self.enemies.append(Enemy())
                    break
        
        # Проверяем столкновения врагов с игроком
        for enemy in self.enemies[:]:
            if self.player.distance(enemy) < 25:  # Если враг коснулся игрока
                enemy.hideturtle()
                self.enemies.remove(enemy)
                self.enemies.append(Enemy())  # Новый враг вместо этого
                
                # Отнимаем жизнь
                self.lives -= 1
                self.update_lives_display()
                
                print(f"Потеряна жизнь! Осталось: {self.lives}")
                
                # Проверяем, не закончились ли жизни
                if self.lives <= 0:
                    print("Игра окончена! Кончились жизни.")
                    self.show_game_over_lives()
                    return True  # Игра окончена
    
    def show_game_over_lives(self):
        """Показывает сообщение об окончании игры (версия с жизнями)"""
        game_over = turtle.Turtle()
        game_over.hideturtle()
        game_over.color("red")
        game_over.penup()
        game_over.goto(0, 0)
        game_over.write("ИГРА ОКОНЧЕНА\nКончились жизни!\n\n", 
                       align="center", font=("Arial", 24, "bold"))
        
        # Показываем итоговый счёт
        score_text = turtle.Turtle()
        score_text.hideturtle()
        score_text.color("yellow")
        score_text.penup()
        score_text.goto(0, -50)
        score_text.write(f"Ваш счёт: {self.score}", 
                        align="center", font=("Arial", 20, "normal"))
        
        # Предлагаем сыграть ещё раз
        restart_text = turtle.Turtle()
        restart_text.hideturtle()
        restart_text.color("cyan")
        restart_text.penup()
        restart_text.goto(0, -100)
        restart_text.write("Нажмите R чтобы начать заново", 
                          align="center", font=("Arial", 16, "normal"))
        
        # Добавляем обработчик для перезапуска
        self.screen.onkey(self.restart_game, "r")
    
    def restart_game(self):
        """Перезапускает игру"""
        self.screen.clear()
        self.__init__()  # Пересоздаём игру
        self.update()
    
    def update(self):
        """Основной игровой цикл (переопределён для Level 2)"""
        # Движение пуль
        for bullet in self.player.bullets[:]:
            if bullet.move():
                bullet.hideturtle()
                self.player.bullets.remove(bullet)
        
        # Движение врагов
        for enemy in self.enemies:
            if enemy.move():
                self.lives -= 1
                self.update_lives_display()
                
                if self.lives <= 0:
                    self.show_game_over_lives()
                    return
                else:
                    enemy.hideturtle()
                    self.enemies.remove(enemy)
                    self.enemies.append(Enemy())
                    print(f"Враг прорвался! Жизней осталось: {self.lives}")
        
        # Проверка столкновений
        game_over = self.check_collisions()
        if game_over:
            return
        
        # Обновление экрана
        self.screen.update()
        
        # Следующий кадр
        self.screen.ontimer(self.update, 30)

# ==================== ЗАПУСК ИГРЫ ====================
def main():
    """Главное меню для выбора уровня домашнего задания"""
    print("=" * 50)
    print("ДОМАШНЕЕ ЗАДАНИЕ: КОСМИЧЕСКИЙ ЗАЩИТНИК")
    print("=" * 50)
    print("\nВыберите уровень для проверки:")
    print("1. Уровень 1: Игра со счётом на экране")
    print("   - Используется turtle.write()")
    print("   - Счёт отображается вверху экрана")
    print("   - +10 очков за каждого уничтоженного врага")
    print()
    print("2. Уровень 2: Игра с жизнями игрока")
    print("   - У игрока 3 жизни")
    print("   - Жизни отображаются сердечками ♥")
    print("   - Столкновение с врагом отнимает жизнь")
    print("   - Если враг достигает низа - тоже минус жизнь")
    print("   - Можно начать заново по клавише R")
    print()
    
    while True:
        choice = input("Введите номер уровня (1 или 2): ").strip()
        
        if choice == "1":
            print("\nЗапуск Уровня 1...")
            print("Управление: ← → двигаться, ПРОБЕЛ стрелять, ESC выход")
            game = GameLevel1()
            game.run()
            break
            
        elif choice == "2":
            print("\nЗапуск Уровня 2...")
            print("Управление: ← → двигаться, ПРОБЕЛ стрелять")
            print("           R перезапуск, ESC выход")
            game = GameLevel2()
            game.run()
            break
            
        else:
            print("Пожалуйста, введите 1 или 2")

# ==================== РЕШЕНИЕ ДЛЯ УЧЕНИКОВ ====================
"""
ДЛЯ УЧЕНИКОВ:

Вот что нужно сделать для выполнения домашних заданий:

УРОВЕНЬ 1: ДОБАВИТЬ СЧЁТ НА ЭКРАНЕ

1. В класс Game добавьте атрибут self.score = 0
2. Создайте новую черепашку для отображения счёта:
   score_display = turtle.Turtle()
   score_display.hideturtle()
   score_display.penup()
   score_display.goto(-380, 260)
   score_display.color("white")
   
3. Создайте метод для обновления счёта:
   def update_score(self):
       score_display.clear()
       score_display.write(f"Счёт: {self.score}", font=("Arial", 16, "normal"))
       
4. В методе check_collisions() при попадании во врага:
   self.score += 10
   self.update_score()

УРОВЕНЬ 2: ДОБАВИТЬ ЖИЗНИ ИГРОКУ

1. Добавьте атрибут self.lives = 3
2. Создайте черепашку для отображения жизней (как для счёта)
3. Создайте метод update_lives() для отображения жизней
4. В методе update() проверяйте:
   - Если враг коснулся игрока: self.lives -= 1
   - Если враг достиг низа экрана: self.lives -= 1
   - Если self.lives <= 0: игра заканчивается
5. Показывайте сообщение "ИГРА ОКОНЧЕНА" когда жизни кончатся

ПОДСКАЗКА: Используйте self.player.distance(enemy) < 25 для проверки
           столкновения игрока с врагом.
"""

if __name__ == "__main__":
    main()