from collections import deque

# ==============================================================================
# PART 1: THE CUBE MODEL AND MOVE LOGIC
# ==============================================================================

# THE FIX IS HERE: The state string is now the correct length (54) and uses a standard color layout.
# W=White (Up), O=Orange (Left), G=Green (Front), R=Red (Right), B=Blue (Back), Y=Yellow (Down)
SOLVED_STATE_STRING = "WWWWWWWWWOOOOOOOOOGGGGGGGGGRRRRRRRRRBBBBBBBBBYYYYYYYYY"

# Define the indices for each face for easier slicing
U = range(0, 9)
L = range(9, 18)
F = range(18, 27)
R = range(27, 36)
B = range(36, 45)
D = range(45, 54)

# Define all possible moves
ALL_MOVES = ["U", "D", "L", "R", "F", "B", "U'", "D'", "L'", "R'", "F'", "B'", "U2", "D2", "L2", "R2", "F2", "B2"]


class RubiksCube:
    """
    A class to represent and manipulate a 3x3x3 Rubik's Cube.
    """
    def __init__(self, state_string=SOLVED_STATE_STRING):
        """Initializes the cube with a given state string."""
        self.state = list(state_string)

    def __str__(self):
        """Allows us to print the cube's state in a readable format."""
        s = ""
        # A simple 2D text representation of the unrolled cube
        for i in range(0, 9, 3):  # Up face
            s += "      " + " ".join(self.state[U.start + i : U.start + i + 3]) + "\n"
        s += "\n"
        for i in range(0, 9, 3):  # Middle layer of faces
            s += " ".join(self.state[L.start + i : L.start + i + 3]) + "  "
            s += " ".join(self.state[F.start + i : F.start + i + 3]) + "  "
            s += " ".join(self.state[R.start + i : R.start + i + 3]) + "  "
            s += " ".join(self.state[B.start + i : B.start + i + 3]) + "\n"
        s += "\n"
        for i in range(0, 9, 3):  # Down face
            s += "      " + " ".join(self.state[D.start + i : D.start + i + 3]) + "\n"
        return s

    def get_state_string(self):
        """Returns the state as an immutable string, suitable for dictionary keys or sets."""
        return "".join(self.state)

    def is_solved(self):
        """Checks if the cube is in the solved state."""
        return self.get_state_string() == SOLVED_STATE_STRING

    def apply_sequence(self, sequence):
        """Applies a sequence of moves (e.g., "R U F'") to the cube."""
        moves = sequence.split()
        for move in moves:
            self.move(move)

    def _rotate_face_clockwise(self, face_indices):
        """Helper function to rotate the stickers on a single face clockwise."""
        s = self.state
        fi = face_indices
        s[fi.start+0], s[fi.start+1], s[fi.start+2], s[fi.start+3], s[fi.start+5], s[fi.start+6], s[fi.start+7], s[fi.start+8] = \
        s[fi.start+6], s[fi.start+3], s[fi.start+0], s[fi.start+7], s[fi.start+1], s[fi.start+8], s[fi.start+5], s[fi.start+2]

    def move(self, move_char):
        """Applies a single move to the cube."""
        s = self.state
        if move_char == 'U':
            self._rotate_face_clockwise(U)
            s[B.start+0], s[B.start+1], s[B.start+2], s[R.start+0], s[R.start+1], s[R.start+2], s[F.start+0], s[F.start+1], s[F.start+2], s[L.start+0], s[L.start+1], s[L.start+2] = \
            s[R.start+0], s[R.start+1], s[R.start+2], s[F.start+0], s[F.start+1], s[F.start+2], s[L.start+0], s[L.start+1], s[L.start+2], s[B.start+0], s[B.start+1], s[B.start+2]
        elif move_char == 'D':
            self._rotate_face_clockwise(D)
            s[F.start+6], s[F.start+7], s[F.start+8], s[R.start+6], s[R.start+7], s[R.start+8], s[B.start+6], s[B.start+7], s[B.start+8], s[L.start+6], s[L.start+7], s[L.start+8] = \
            s[R.start+6], s[R.start+7], s[R.start+8], s[B.start+6], s[B.start+7], s[B.start+8], s[L.start+6], s[L.start+7], s[L.start+8], s[F.start+6], s[F.start+7], s[F.start+8]
        elif move_char == 'L':
            self._rotate_face_clockwise(L)
            s[U.start+0], s[U.start+3], s[U.start+6], s[F.start+0], s[F.start+3], s[F.start+6], s[D.start+0], s[D.start+3], s[D.start+6], s[B.start+8], s[B.start+5], s[B.start+2] = \
            s[F.start+0], s[F.start+3], s[F.start+6], s[D.start+0], s[D.start+3], s[D.start+6], s[B.start+8], s[B.start+5], s[B.start+2], s[U.start+0], s[U.start+3], s[U.start+6]
        elif move_char == 'R':
            self._rotate_face_clockwise(R)
            s[U.start+2], s[U.start+5], s[U.start+8], s[B.start+6], s[B.start+3], s[B.start+0], s[D.start+2], s[D.start+5], s[D.start+8], s[F.start+2], s[F.start+5], s[F.start+8] = \
            s[B.start+6], s[B.start+3], s[B.start+0], s[D.start+2], s[D.start+5], s[D.start+8], s[F.start+2], s[F.start+5], s[F.start+8], s[U.start+2], s[U.start+5], s[U.start+8]
        elif move_char == 'F':
            self._rotate_face_clockwise(F)
            s[U.start+6], s[U.start+7], s[U.start+8], s[L.start+8], s[L.start+5], s[L.start+2], s[D.start+2], s[D.start+1], s[D.start+0], s[R.start+0], s[R.start+3], s[R.start+6] = \
            s[L.start+8], s[L.start+5], s[L.start+2], s[D.start+2], s[D.start+1], s[D.start+0], s[R.start+0], s[R.start+3], s[R.start+6], s[U.start+6], s[U.start+7], s[U.start+8]
        elif move_char == 'B':
            self._rotate_face_clockwise(B)
            s[U.start+2], s[U.start+1], s[U.start+0], s[R.start+8], s[R.start+5], s[R.start+2], s[D.start+6], s[D.start+7], s[D.start+8], s[L.start+0], s[L.start+3], s[L.start+6] = \
            s[R.start+8], s[R.start+5], s[R.start+2], s[D.start+6], s[D.start+7], s[D.start+8], s[L.start+0], s[L.start+3], s[L.start+6], s[U.start+2], s[U.start+1], s[U.start+0]
        elif move_char == "U'": self.move('U'); self.move('U'); self.move('U')
        elif move_char == "D'": self.move('D'); self.move('D'); self.move('D')
        elif move_char == "L'": self.move('L'); self.move('L'); self.move('L')
        elif move_char == "R'": self.move('R'); self.move('R'); self.move('R')
        elif move_char == "F'": self.move('F'); self.move('F'); self.move('F')
        elif move_char == "B'": self.move('B'); self.move('B'); self.move('B')
        elif move_char == "U2": self.move('U'); self.move('U')
        elif move_char == "D2": self.move('D'); self.move('D')
        elif move_char == "L2": self.move('L'); self.move('L')
        elif move_char == "R2": self.move('R'); self.move('R')
        elif move_char == "F2": self.move('F'); self.move('F')
        elif move_char == "B2": self.move('B'); self.move('B')

# ==============================================================================
# PART 2: THE BFS SOLVER ALGORITHM
# ==============================================================================
def bfs_solver(scrambled_cube):
    if scrambled_cube.is_solved(): return "Cube is already solved!"
    queue = deque([(scrambled_cube.get_state_string(), "")]) 
    visited = {scrambled_cube.get_state_string()}
    print("Starting BFS solver...")
    while queue:
        current_state_str, current_path = queue.popleft()
        for move in ALL_MOVES:
            temp_cube = RubiksCube(current_state_str)
            temp_cube.move(move)
            new_state_str = temp_cube.get_state_string()
            if new_state_str == SOLVED_STATE_STRING:
                return (current_path + " " + move).strip()
            if new_state_str not in visited:
                visited.add(new_state_str)
                new_path = (current_path + " " + move).strip()
                queue.append((new_state_str, new_path))
    return None

# ==============================================================================
# PART 3: MAIN EXECUTION BLOCK 
# ==============================================================================
if __name__ == "__main__":
    my_cube = RubiksCube()
    
    # --- Choose a scramble to test ---

    # Scrambles (solves instantly)
    # scramble_moves = "F U' R"
    scramble_moves = "R' D F2 U' B"

    # scramble_moves = "L D B' U" 
    
    # --------------------------------

    print("Initial Solved Cube:")
    print(my_cube)
    
    print(f"Applying scramble: {scramble_moves}")
    my_cube.apply_sequence(scramble_moves)
    
    print("\nScrambled Cube State:")
    print(my_cube)
    
    # --- Time the solver ---
    import time
    start_time = time.time()
    solution_path = bfs_solver(my_cube)
    end_time = time.time()
    # ---

    if solution_path:
        print(f"\nSolution Found! ({len(solution_path.split())} moves)")
        print(f"Path: {solution_path}")
        print(f"Time taken: {end_time - start_time:.4f} seconds")
        
        print("\nVerifying solution...")
        verification_cube = RubiksCube()
        verification_cube.apply_sequence(scramble_moves)
        verification_cube.apply_sequence(solution_path)
        
        if verification_cube.is_solved():
            print("Verification successful! The cube is solved.")
        else:
            print("Verification FAILED.")
    else:
        print("No solution was found.")