from manim import *
import time

class SVDDecomposition(Scene):
    def construct(self):
        # Title
        title = Text("Singular Value Decomposition in Transformer²", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create matrices
        W = Matrix([["w_{11}", "w_{12}"], 
                   ["w_{21}", "w_{22}"]])
        equals = MathTex("=")
        U = Matrix([["u_{11}", "u_{12}"], 
                   ["u_{21}", "u_{22}"]])
        sigma = Matrix([[r"\sigma_1", "0"], 
                      ["0", r"\sigma_2"]])
        V_t = Matrix([["v_{11}", "v_{12}"], 
                     ["v_{21}", "v_{22}"]])
        
        # Arrange matrices
        matrices = VGroup(W, equals, U, sigma, V_t).arrange(RIGHT)
        matrices.next_to(title, DOWN, buff=1)
        
        # Annotations
        W_label = Text("Weight Matrix", font_size=24)
        U_label = Text("Left Singular\nVectors", font_size=24)
        sigma_label = Text("Singular Values\n(Adapted)", font_size=24)
        V_label = Text("Right Singular\nVectors", font_size=24)
        
        W_label.next_to(W, DOWN)
        U_label.next_to(U, DOWN)
        sigma_label.next_to(sigma, DOWN)
        V_label.next_to(V_t, DOWN)
        
        labels = VGroup(W_label, U_label, sigma_label, V_label)
        
        # Animations
        self.play(Write(W), Write(W_label))
        self.wait()
        
        self.play(
            Write(equals),
            Write(U),
            Write(sigma),
            Write(V_t),
            Write(U_label),
            Write(sigma_label),
            Write(V_label)
        )
        self.wait()
        
        # Highlight singular values that get adapted
        box = SurroundingRectangle(sigma, color=YELLOW)
        highlight_text = Text("Only these values\nare modified", font_size=24, color=YELLOW)
        highlight_text.next_to(box, UP)
        
        self.play(Create(box), Write(highlight_text))
        self.wait()
        
        # Show expert mixing
        expert_title = Text("Expert Vector Mixing", font_size=36)
        expert_title.to_edge(UP)
        
        expert1 = Matrix([["0.8"], ["1.2"]], element_alignment_corner=DR)
        expert2 = Matrix([["1.5"], ["0.7"]], element_alignment_corner=DR)
        plus = MathTex("+")
        mixed = Matrix([["1.15"], ["0.95"]], element_alignment_corner=DR)
        
        expert_eq = VGroup(expert1, plus, expert2, MathTex("="), mixed).arrange(RIGHT)
        expert_eq.next_to(expert_title, DOWN, buff=1)
        
        self.play(
            FadeOut(VGroup(title, matrices, labels, box, highlight_text)),
            Write(expert_title)
        )
        
        self.play(Write(expert_eq))
        self.wait()
        
        # Add explanation
        explanation = Text(
            "Expert vectors are combined to adapt\n"
            "the model for specific tasks",
            font_size=24
        )
        explanation.next_to(expert_eq, DOWN, buff=0.5)
        
        self.play(Write(explanation))
        self.wait(2)

class TwoPassMechanism(Scene):
    def construct(self):
        # Title
        title = Text("Two-Pass Inference in Transformer²", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create flow diagram
        input_text = Text("Input Query", font_size=24)
        first_pass = Text("First Pass:\nTask Identification", font_size=24)
        second_pass = Text("Second Pass:\nExpert Mixing", font_size=24)
        output = Text("Generated Response", font_size=24)
        
        # Arrange elements
        elements = VGroup(input_text, first_pass, second_pass, output).arrange(RIGHT, buff=1)
        elements.next_to(title, DOWN, buff=1)
        
        # Add arrows
        arrows = VGroup(
            Arrow(input_text.get_right(), first_pass.get_left()),
            Arrow(first_pass.get_right(), second_pass.get_left()),
            Arrow(second_pass.get_right(), output.get_left())
        )
        
        # Animations
        self.play(Write(input_text))
        self.wait()
        
        for arrow, element in zip(arrows, [first_pass, second_pass, output]):
            self.play(
                Create(arrow),
                Write(element)
            )
            self.wait()
        
        # Add explanations
        first_pass_detail = Text(
            "• Analyzes query type\n"
            "• Identifies required skills\n"
            "• Selects relevant experts",
            font_size=20
        ).next_to(first_pass, DOWN, buff=0.5)
        
        second_pass_detail = Text(
            "• Combines expert vectors\n"
            "• Adapts model weights\n"
            "• Generates response",
            font_size=20
        ).next_to(second_pass, DOWN, buff=0.5)
        
        self.play(
            Write(first_pass_detail),
            Write(second_pass_detail)
        )
        self.wait(2)

def handle_permission_error(func, path, exc_info):
    """Handles the PermissionError by retrying with a delay."""
    import time
    import errno
    if exc_info[0] == PermissionError:
        print(f"PermissionError encountered: {exc_info[1]}")
        time.sleep(1)  # Wait for 1 second
        try:
            func(path)  # Retry the operation
            print(f"Successfully deleted {path} after retry.")
        except Exception as e:
            print(f"Failed to delete {path} after retry: {e}")

if __name__ == "__main__":
    import os
    import shutil
    
    # Configure Manim to handle PermissionError during cleanup
    config.delete_temp_dir = False  # Prevent immediate deletion
    
    # This will render both scenes when the script is run
    scenes = [SVDDecomposition, TwoPassMechanism]
    
    for scene in scenes:
        scene().render()
    
    # Custom cleanup with error handling
    temp_dir = config.get_dir("temp_dir")
    if temp_dir.exists():
        shutil.rmtree(temp_dir, onerror=handle_permission_error)
    
    print("Rendering complete. Temporary files cleaned up with error handling.")
