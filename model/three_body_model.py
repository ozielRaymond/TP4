import math
import random
import pymunk

from PyQt6.QtCore import QObject


class ThreeBodyModel(QObject):

    def __init__(self):
        super().__init__()

        self.G = 2000000

        self.mass1 = 5
        self.mass2 = 5
        self.mass3 = 5

        self.orbite_demo()
        self.position_initiale1 = self.positon1
        self.position_initiale2 = self.positon2
        self.position_initiale3 = self.positon3

        self.init_simulation()

    def appliquer_force(self, ball1_body, ball2_body, ball3_body, pos1, pos2, pos3, distance1, distance2, distance3,
                        direction1, direction2, direction3):
        force_resultat1 = self.G * ball1_body.mass * ball2_body.mass / (distance1 ** 2)
        force1 = direction1.normalized() * force_resultat1

        force_resultat2 = self.G * ball1_body.mass * ball3_body.mass / (distance2 ** 2)
        force2 = direction2.normalized() * force_resultat2

        force_resultat3 = self.G * ball2_body.mass * ball3_body.mass / (distance3 ** 2)
        force3 = direction3.normalized() * force_resultat3

        point1 = (pos1.x, pos1.y)
        point2 = (pos2.x, pos2.y)
        point3 = (pos3.x, pos3.y)

        # attraction
        ball1_body.apply_force_at_world_point(force1, point1)
        ball2_body.apply_force_at_world_point(-force1, point2)

        ball1_body.apply_force_at_world_point(force2, point1)
        ball3_body.apply_force_at_world_point(-force2, point3)

        ball2_body.apply_force_at_world_point(force3, point2)
        ball3_body.apply_force_at_world_point(-force3, point3)

    def init_simulation(self):
        # Espace
        self.space = pymunk.Space()
        self.space.damping = 1

        self.space.iterations = 30
        self.space.collision_slop = 0.1

        # --- BOULE 1 -----------------------------------------------
        self.ball1_radius = 20
        # l'objet physique de la balle est créé avec un corps dynamique et une forme circulaire
        self.ball1_body = pymunk.Body(self.mass1, pymunk.moment_for_circle(self.mass1, 0, self.ball1_radius))
        self.ball1_body.position = self.positon1
        self.ball1_body.velocity = self.velocity1

        # l'objet forme de la balle est créé avec un cercle et associé au corps dynamique
        ball_shape = pymunk.Circle(self.ball1_body, self.ball1_radius)
        ball_shape.filter = pymunk.ShapeFilter(group=1)

        self.space.add(self.ball1_body, ball_shape)

        # --- BOULE 2 -----------------------------------------------
        self.ball2_radius = 20

        self.ball2_body = pymunk.Body(self.mass2, pymunk.moment_for_circle(self.mass2, 0, self.ball2_radius))
        self.ball2_body.position = self.positon2
        self.ball2_body.velocity = self.velocity2

        ball2_shape = pymunk.Circle(self.ball2_body, self.ball2_radius)
        ball2_shape.filter = pymunk.ShapeFilter(group=1)

        self.space.add(self.ball2_body, ball2_shape)

        # --- BOULE 3 -----------------------------------------------
        self.ball3_radius = 20
        # l'objet physique de la balle est créé avec un corps dynamique et une forme circulaire
        self.ball3_body = pymunk.Body(self.mass3, pymunk.moment_for_circle(self.mass3, 0, self.ball3_radius))
        self.ball3_body.position = self.positon3
        self.ball3_body.velocity = self.velocity3

        # l'objet forme de la balle est créé avec un cercle et associé au corps dynamique
        ball3_shape = pymunk.Circle(self.ball3_body, self.ball3_radius)
        ball3_shape.filter = pymunk.ShapeFilter(group=1)

        self.space.add(self.ball3_body, ball3_shape)

        self.simulation_prete = True

    # Utilisation de l'IA pour le calcul des positions et des vitesses initiales pour obtenir le triangle de lagrange
    def triangle_lagrange(self):
        G = 2000000
        m = 5
        l = 200
        centre_x = 500
        centre_y = 200

        self.G = G
        self.mass1 = m
        self.mass2 = m
        self.mass3 = m

        # Rayon du cercle passant par les sommets du triangle
        r = l / math.sqrt(3)

        # Vitesse d'une masse sur son orbite circulaire
        v = math.sqrt(G * m / l)
        vx = v * math.sqrt(3) / 2
        vy = v / 2

        # Positions des trois sommets
        self.positon1 = (centre_x + r, centre_y)
        self.positon2 = (centre_x - r / 2, centre_y + l / 2)
        self.positon3 = (centre_x - r / 2, centre_y - l / 2)

        # Vitesses tangentielles pour une rotation antihoraire
        self.velocity1 = (0, v)
        self.velocity2 = (-vx, -vy)
        self.velocity3 = (vx, -vy)

    # Utilisation de l'IA pour le calcul des positions et des vitesses initiales pour obtenir l'orbite de Moore–Chenciner–Montgomery
    def orbite_demo(self):
        G = 2000000
        m = 5  # les trois masses doivent être égales
        l = 200

        self.G = G

        self.mass1 = m
        self.mass2 = m
        self.mass3 = m

        v = math.sqrt(G * m / l)

        x, y = 0.97000436, 0.24308753
        vx3, vy3 = -0.93240737, -0.86473146
        vx12, vy12 = 0.46620369, 0.43236573

        self.positon1 = 500 - l * x, 200 + l * y
        self.positon2 = 500 + l * x, 200 - l * y
        self.positon3 = 500, 200

        self.velocity1 = v * vx12, v * vy12
        self.velocity2 = v * vx12, v * vy12
        self.velocity3 = v * vx3, v * vy3

    def deux_planetes_orbite(self):
        # Deux petites boules (rouge et cyan) tournent autour d'une grosse boule centrale (jaune).
        # Valeurs validées en simulation : les deux orbites restent presque circulaires.
        G = 1000000
        masse_centre = 10
        masse_planete = 0.2
        centre_x, centre_y = 500, 200
        rayon_interne = 150
        rayon_externe = 300

        self.G = G

        self.mass1 = masse_planete
        self.mass2 = masse_planete
        self.mass3 = masse_centre

        # Vitesse circulaire = racine(G * masse de ce qui est à l'intérieur / rayon)
        v_interne = math.sqrt(G * (masse_centre + masse_planete) / rayon_interne)
        v_externe = math.sqrt(G * (masse_centre + 2 * masse_planete) / rayon_externe)

        # Vitesse du système (centre + planète interne) pour que la quantité de mouvement totale soit nulle
        masse_totale = masse_centre + 2 * masse_planete
        v_systeme = -masse_planete * v_externe / masse_totale
        v_centre = v_systeme + masse_planete * v_interne / (masse_centre + masse_planete)

        # Planète 1 à gauche, planète 2 à droite, les deux tournent dans le sens antihoraire
        self.positon1 = (centre_x - rayon_interne, centre_y)
        self.positon2 = (centre_x + rayon_externe, centre_y)
        self.positon3 = (centre_x, centre_y)

        self.velocity1 = (0, v_centre - v_interne)
        self.velocity2 = (0, v_systeme + v_externe)
        self.velocity3 = (0, v_centre)

    def random_preset(self):
        gravity_factor = 1000000

        random_gravitation = random.randint(gravity_factor, 10 * gravity_factor)
        self.G = random_gravitation

        self.mass1 = random.randint(1, 10)
        self.mass2 = random.randint(1, 10)
        self.mass3 = random.randint(1, 10)

        random_pos_1 = (random.randint(100, 900), random.randint(80, 320))

        while True:
            random_pos_2 = (random.randint(100, 900), random.randint(80, 320))
            if math.dist(random_pos_1, random_pos_2) >= 100:
                break

        while True:
            random_pos_3 = (random.randint(100, 900), random.randint(80, 320))
            if math.dist(random_pos_3, random_pos_1) >= 100 and math.dist(random_pos_3, random_pos_2) >= 100:
                break

        self.positon1 = random_pos_1
        self.positon2 = random_pos_2
        self.positon3 = random_pos_3

        random_speed_1x = random.randint(0, 300)
        random_speed_2x = random.randint(0, 300)
        random_speed_3x = random.randint(0, 300)

        random_speed_1y = random.randint(0, 300)
        random_speed_2y = random.randint(0, 300)
        random_speed_3y = random.randint(0, 300)

        random_sign_1x = random.randint(0, 1) * 2 - 1
        random_sign_2x = random.randint(0, 1) * 2 - 1
        random_sign_3x = random.randint(0, 1) * 2 - 1

        random_sign_1y = random.randint(0, 1) * 2 - 1
        random_sign_2y = random.randint(0, 1) * 2 - 1
        random_sign_3y = random.randint(0, 1) * 2 - 1

        self.velocity1 = (random_speed_1x * random_sign_1x, random_speed_1y * random_sign_1y)
        self.velocity2 = (random_speed_2x * random_sign_2x, random_speed_2y * random_sign_2y)
        self.velocity3 = (random_speed_3x * random_sign_3x, random_speed_3y * random_sign_3y)
