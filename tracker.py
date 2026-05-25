import math


class Tracker:
    def __init__(self):
        # Store the center positions of the persons
        self.center_points = {}
        # Keep the count of the IDs
        # each time a new person id detected, the count will increase by one
        self.id_count = 0


    def update(self, persons_rect):
        # persons boxes and ids
        persons_bbs_ids = []

        # Get center point of a new person
        for rect in persons_rect:
            x, y, w, h = rect
            cx = (x + x + w) // 2
            cy = (y + y + h) // 2

            # Find out if that person was detected already
            same_person_detected = False
            for id, pt in self.center_points.items():
                dist = math.hypot(cx - pt[0], cy - pt[1])

                if dist < 35:
                    self.center_points[id] = (cx, cy)
                    persons_bbs_ids.append([x, y, w, h, id])
                    same_person_detected = True
                    break

            # New person is detected we assign the ID to that person
            if same_person_detected is False:
                self.center_points[self.id_count] = (cx, cy)
                persons_bbs_ids.append([x, y, w, h, self.id_count])
                self.id_count += 1

        # Clean the dictionary by center points to remove IDS not used anymore
        new_center_points = {}
        for person_bb_id in persons_bbs_ids:
            _, _, _, _, person_id = person_bb_id
            center = self.center_points[person_id]
            new_center_points[person_id] = center

        # Update dictionary with IDs not used removed
        self.center_points = new_center_points.copy()
        return persons_bbs_ids