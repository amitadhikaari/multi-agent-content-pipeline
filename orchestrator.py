from agents.researcher import researcher
from agents.writer import writer
from agents.editor import editor
from agents.publisher import publisher

class Orchestrator:

    def run_pipeline(self, topic):

        print("\n[Orchestrator] Delegating to Researcher...\n")
        research_output = researcher(topic)

        print("\n[Orchestrator] Delegating to Writer...\n")
        draft = writer(research_output)

        print("\n[Orchestrator] Delegating to Editor...\n")
        edited_content = editor(draft)

        print("\n[Orchestrator] Delegating to Publisher...\n")
        final_output = publisher(edited_content)

        return final_output