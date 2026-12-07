from entities import AnimatedSprites



class Player(AnimatedSprites):
  def __init__(self, pos, frames, groups, animation_speed=10):
    super().__init__(pos, frames, groups, animation_speed) 
    
    self.pos = (100, 200) 
    
    
    
    
    
