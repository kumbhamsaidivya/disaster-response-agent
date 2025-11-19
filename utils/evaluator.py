class AgentEvaluator:
    def evaluate(self, input_text, output_text):
        if len(output_text) == 0:
            return "Fail"
        return "Pass"
