# Implementing a class representing the essential features and behaviours 
# of a particle in the swarm

class particle:
    def __init__(self, position, velocity, pBest, gBest, fitness):

        self.position = position
        self.velocity = velocity
        self.pBest = pBest
        self.gBest = gBest
        self.fitness = fitness

    def velocity_update(self, w, c1, c2, r1, r2):
        # A method which updates the particle velocity.
        # It is supposed to happen before position_update method
        1st_term = w * self.velocity
        2nd_term = c1 * r1 * (self.pBest - self.position)
        3rd_term = c2 * r2 * (self.gBest - self.position) 
        self.velocity = 1st_term + 2nd_term + 3rd_term

    def position_update(self):
        # A method which updates the particle position, i.e the solution schedule.
        # It is supposed to happen after velocity_update method
        self.position = self.position + self.velocity

        # Add the part to guarantee that the position (i.e the solution schedule)
        # satisfies the problem constraint after updating it

    def compute_fitness(self, objective_function: str = "makespan"):
        # Compute the fitness solution, i.e the objective function of the schedule.
        # in a 1st time, we choose the makespan as an objective.

        current_fitness = 0

        # Define the logic of calculating fitness/objective function (i.e the makespan)
        # From the disjunctive graph structure of the solution

        return current_fitness

    def update_best_positions(self):
        # Update pBest and gBest depending of the current fitness
        current_fitness = self.compute_fitness()

        if current_fitness < self.pBest:
            self.pBest = current_fitness
        
        if current_fitness < self.gBest:
            self.gBest = current_fitness

    




