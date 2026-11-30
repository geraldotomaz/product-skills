# Schemas and component catalog

Generic shapes; rename fields to match your product.

## Interactive component catalog (example)

Adapt to the components your product really ships.

**Passive (no inference cost):** `text` (markdown: hooks, theory, synthesis,
transfer), `tip` (highlighted insight), `video` (player, optional chapters and
transcript).

**Active-static (no inference cost, local validation):** quiz (answer
pre-defined), flashcards (front/back, spaced repetition), scenario menu
(choices with pre-written outcomes; great for prior knowledge), scheduler
(commit to a real-world practice slot), skill radar (self-assessment across
skill dimensions).

**Active-AI (inference cost when the learner engages):** voice coach (spoken
practice with AI evaluation), audio recorder (record, transcribe, feedback),
open reflection (written answer, AI responds), roleplay simulator.

| Pedagogical need | Component | Why |
|---|---|---|
| Check existing knowledge | Scenario menu | Low-stakes, fast, reveals the starting point |
| Memorize terms | Flashcards | Proven for declarative knowledge |
| Test understanding | Quiz | Immediate feedback, gamifiable |
| Practise a verbal skill | Voice coach / recorder | Voice is the real skill |
| Reflect on experience | Open reflection | Personal connection |
| Rehearse scenarios | Roleplay | Safe practice space |
| Commit to action | Scheduler | Bridges learning to life |
| Self-assess progress | Skill radar | Metacognition, visible growth |

Cost design: put the expensive (AI) components where they create the most
learning (practice and feedback); everything else is pre-generated and
validated locally.

## Path generation output

```json
{
  "paths": [
    {
      "name": "string (expert's language, <=5 words)",
      "description": "1-2 sentences, expert's tone",
      "icon": "icon-name",
      "dimension_ids": ["d1"],
      "kolb_structure": "what cycle 1 covers vs cycle 2 (internal)",
      "steps": [
        {
          "title": "expert's terminology",
          "icon": "icon-name",
          "step_type": "lesson | challenge | reward",
          "estimated_minutes": 5,
          "pedagogical_intent": "Kolb phase + Gagne emphasis (internal, never shown)",
          "source_ref": {"module_idx": 0, "lesson_idx": 2},
          "content_objects": [
            {
              "type": "text | tip | video | interactive",
              "pedagogical_role": "attention | objective | prior_knowledge | content | guidance | practice | assessment | retention_transfer",
              "data": {}
            }
          ]
        }
      ]
    }
  ]
}
```

Tagging every object with its `pedagogical_role` is what makes automated QA
possible (count events per step, find the objective line for neighbour
context, check practice exists).

## AI-evaluated practice object

```json
{
  "type": "interactive",
  "pedagogical_role": "practice",
  "data": {
    "component": "VoiceCoach",
    "props": {
      "instruction": "what the learner sees, in the expert's voice",
      "evaluation_prompt": "how the AI evaluates, using the expert's criteria",
      "success_criteria": "binary completion check",
      "fallback_feedback": "encouragement in the expert's tone if evaluation fails",
      "skip_allowed": true,
      "max_attempts": 3
    }
  }
}
```

The `evaluation_prompt` is itself an LLM-as-judge: give it the expert's
criteria as a named list, ask for per-criterion feedback, and always define a
fallback so a failed evaluation never strands the learner.

## Expert voice profile (extraction output)

```json
{
  "voice_profile": {
    "tone": "e.g. direct, warm, motivational without being cheesy",
    "formality": "informal | conversational | professional | academic",
    "vocabulary": ["terms the expert repeats"],
    "avoid": ["terms or styles the expert never uses"],
    "signature_phrases": ["short quotes that capture the voice"],
    "language": "detected from transcripts, e.g. en-US | es | pt-BR",
    "addressing_style": "how they address learners"
  },
  "methodology": {
    "framework_name": "their method's name",
    "core_concepts": [{"name": "", "definition": "in their words", "source_lesson": "0.2"}],
    "teaching_sequence": "how they naturally order teaching",
    "signature_exercises": ["exercises from their live teaching"]
  },
  "examples_bank": {
    "stories": [], "analogies": [], "case_studies": []
  }
}
```

Cache the profile once per expert and inject it into every generation call
(paths, onboarding, insertion, community content).
