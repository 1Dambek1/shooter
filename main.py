import random
import arcade

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Пример стрельбы в Arcade (правильно рисуем спрайты)"

class Bullet(arcade.Sprite):
    def __init__(self,speed):
        super().__init__()
        self.speed = speed
    def update(self, delta_time):
        self.center_y += self.speed
        if self.top > SCREEN_HEIGHT:
            self.remove_from_sprite_lists()

class Player(arcade.Sprite):
    def __init__(self, start_x, start_y):
        super().__init__()
        self.texture = arcade.make_soft_square_texture(40, arcade.color.GREEN, 255,255)
        self.center_x = start_x
        self.center_y = start_y
        self.speed = 15
        self.change_x = 0
    def update(self, delta_time, *args, **kwargs):
        if self.right < SCREEN_WIDTH and self.left > 0:
         self.center_x += self.change_x
        else:
            self.change_x = -self.change_x
            self.center_x += self.change_x


class Monster(arcade.Sprite):
    def __init__(self, window, center_x, health = 1, speed=2):
        super().__init__()
        self.speed = speed
        self.center_y = SCREEN_HEIGHT + random.randint(20,100)
        self.center_x = center_x
        self.health = health
        self.window = window
    def update(self, delta_time, *args, **kwargs):
        if self.health <= 0 :
            self.remove_from_sprite_lists()
        if self.bottom < 0:
            self.remove_from_sprite_lists()
            self.window.game_over = True


        self.center_y -= self.speed

class MyGame(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        self.player_list = None
        self.bullet_list = None
        self.monster_list = None
        self.player = None
        self.monsters = random.randint(8,12)
        self.game_over = False
        self.text = None

    def setup(self):
        # SpriteList для игрока (может быть и одна спрайт-лист для всех)
        arcade.set_background_color(arcade.color.SKY_BLUE)
        self.player_list = arcade.SpriteList()
        # Список пуль
        self.bullet_list = arcade.SpriteList()

        # Список монстров
        self.monster_list = arcade.SpriteList()
        for i in range(self.monsters):
            monster = Monster(self, random.randint(20,SCREEN_WIDTH-40))
            monster.texture = arcade.make_soft_square_texture(50, arcade.color.RED, 255,255)
            self.monster_list.append(monster)

        # Создаём игрока как SpriteSolidColor и добавляем в список
        self.player = Player(40, 40)
        self.player.center_x = SCREEN_WIDTH / 2
        self.player.center_y = 50
        self.player_list.append(self.player)

    def on_draw(self):
        self.clear()          # Очистить экран
        if not self.game_over:
         self.player_list.draw()       # Рисуем игрока через SpriteList
         self.bullet_list.draw()       # Рисуем пули
         self.monster_list.draw()      # Рисуем монстров
        else:
            arcade.Text(
                "GAME OVER",
                SCREEN_WIDTH / 2,
                SCREEN_HEIGHT / 2,
                arcade.color.RED,
                50,
                anchor_x="center",
                anchor_y="center"
            ).draw()

        if len(self.monster_list) < self.monsters-2:
               for i in range(self.monsters-len(self.monster_list)):
                        monster = Monster(self,random.randint(20,SCREEN_WIDTH-40))
                        monster.texture = arcade.make_soft_square_texture(50, arcade.color.RED, 255,255)
                        self.monster_list.append(monster)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.SPACE:
            bullet = Bullet(10)
            bullet.texture = arcade.make_circle_texture(20, arcade.color.RED)
            bullet.center_x = self.player.center_x
            bullet.center_y = self.player.center_y + 20
            self.bullet_list.append(bullet)

        elif key == arcade.key.A:
            self.player.change_x = -20
        elif key == arcade.key.D:
            self.player.change_x = 20
    def on_key_release(self, symbol, modifiers):

         if symbol == arcade.key.A:
             self.player.change_x = 0
         elif symbol == arcade.key.D:
             self.player.change_x = 0
         return super().on_key_release(symbol, modifiers)

    def on_update(self, delta_time):
        self.bullet_list.update(delta_time=delta_time)
        self.player_list.update(delta_time=delta_time)
        self.monster_list.update(delta_time=delta_time)
        for bullet in self.bullet_list:
         for monster in self.monster_list:
            if arcade.check_for_collision(bullet, monster):
                monster.health = 0
                bullet.remove_from_sprite_lists()

        if arcade.check_for_collision_with_list(self.player, self.monster_list):
            self.game_over = True



if __name__ == "__main__":
    game = MyGame()
    game.setup()
    arcade.run()
