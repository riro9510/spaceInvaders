import arcade

class TestWindow(arcade.Window):
    def __init__(self):
        super().__init__(800, 600, "Test Arcade")
        self.background_color = arcade.color.BLACK
    
    def on_draw(self):
        self.clear()
        arcade.draw_text("¡Arcade funciona!", 250, 300, arcade.color.WHITE, 24)

TestWindow()
arcade.run()
