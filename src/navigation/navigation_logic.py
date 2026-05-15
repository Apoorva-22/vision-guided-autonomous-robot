class NavigationController:
    def __init__(self, frame_width=640):
        self.frame_center = frame_width // 2
        self.center_tolerance = 80

    def get_navigation_command(self, faces):
        if len(faces) == 0:
            return "SEARCHING"

        x, y, w, h = faces[0]

        face_center_x = x + (w // 2)

        # Face position logic
        if face_center_x < self.frame_center - self.center_tolerance:
            return "MOVE LEFT"

        elif face_center_x > self.frame_center + self.center_tolerance:
            return "MOVE RIGHT"

        # Distance estimation using face width
        elif w < 120:
            return "MOVE FORWARD"

        else:
            return "STOP"