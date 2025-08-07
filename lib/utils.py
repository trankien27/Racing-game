def check_collision(player, obstacle_list):
    for obs in obstacle_list:
        if player.rect.colliderect(obs.rect):
            intersection = player.rect.clip(obs.rect)
            if intersection.width >= 20 and intersection.height >= 20:
                return True
    return False
