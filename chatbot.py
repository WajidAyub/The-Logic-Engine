import time
import logging
from typing import Dict, Optional, Tuple

# Configure enterprise-grade logging to simulate a production server environment
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)-8s | %(module)s | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger("LogicEngine")

class LogicEngine:
    """
    Phase 1: Deterministic Control Layer / Rule-Based Guardrails.
    
    This class acts as a 'white-box' interpreter ensuring zero hallucination risk
    before passing complex queries to a probabilistic Large Language Model (LLM).
    """

    def __init__(self):
        # The Knowledge Base utilizes Hash Maps for O(1) lookup complexity,
        # completely avoiding the anti-pattern O(n) if-elif ladder.
        self.knowledge_base: Dict[str, str] = {
            'hello': 'Hi there! Welcome to the DecodeLabs Logic Engine.',
            'hi': 'Hello! How can I assist you with your AI training today?',
            'who are you': 'I am the Phase 1 Rule-Based AI Chatbot, built as your foundational Logic Skeleton.',
            'what is ai': 'Artificial Intelligence is the simulation of human intelligence by machines.',
            'what is decodelabs': 'DecodeLabs is an industrial training platform for future AI engineers.',
            'help': 'I am a deterministic guardrail. Try saying "hello", "what is ai", or "who are you".'
        }
        
        self.exit_commands = {'exit', 'quit', 'bye', 'shutdown'}
        logger.info("Logic Engine initialized. Hash map loaded with %d intents.", len(self.knowledge_base))

    def sanitize_input(self, raw_input: str) -> str:
        """
        IPO Phase 1: Input & Sanitization
        Normalizes the raw string to handle case variance and trailing whitespace.
        """
        return raw_input.lower().strip()

    def pass_to_llm(self, user_input: str) -> str:
        """
        The Hybrid Architecture (Fallback)
        Passes unprocessed queries to the generative probabilistic core.
        """
        logger.info("Intent not found in deterministic rules. Routing to LLM core...")
        
        # Simulating API latency for the Large Language Model
        time.sleep(1.2)
        return f"[LLM Placeholder] I am currently a Rule-Based skeleton. In the future, my generative core will process: '{user_input}'"

    def match_intent(self, clean_input: str) -> Optional[str]:
        """
        IPO Phase 2: Process (The Logic Skeleton)
        Atomic operation: Instant lookup via O(1) Dictionary mapping.
        """
        return self.knowledge_base.get(clean_input)

    def process(self, raw_input: str) -> Tuple[bool, str]:
        """
        Orchestrates the IPO (Input-Process-Output) model architecture.
        Returns a tuple: (should_continue_loop, response_string).
        """
        clean_input = self.sanitize_input(raw_input)

        # Ignore empty inputs
        if not clean_input:
            return True, ""

        # Trigger Kill Command
        if clean_input in self.exit_commands:
            logger.info("Kill command received. Initiating shutdown sequence.")
            return False, "Terminating continuous loop. Goodbye!"

        # Attempt deterministic rule match for 100% safety and speed
        response = self.match_intent(clean_input)

        if response:
            logger.info("Deterministic rule matched. Delivering instant response (Speed).")
        else:
            # Fallback to generative probabilistic model (Flexibility)
            response = self.pass_to_llm(clean_input)
            
        return True, response

    def run(self):
        """
        The Heartbeat: Infinite cycle listening for standard input.
        """
        print("=" * 65)
        print("      THE LOGIC ENGINE: Deterministic AI Guardrails")
        print("                DecodeLabs | Phase 1 Foundation")
        print("=" * 65)
        print("System online. Enter 'exit' to terminate the process.\n")

        while True:
            try:
                raw_input = input("You: ")
                continue_loop, response = self.process(raw_input)
                
                if response:
                    print(f"Bot: {response}\n")

                if not continue_loop:
                    break

            except KeyboardInterrupt:
                print("\n")
                logger.warning("KeyboardInterrupt detected. Forcing emergency system shutdown.")
                break

if __name__ == "__main__":
    engine = LogicEngine()
    engine.run()
