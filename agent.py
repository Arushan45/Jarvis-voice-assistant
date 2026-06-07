from dotenv import load_dotenv

from livekit import agents
from livekit.agents import (
    Agent,
    AgentServer,
    AgentSession,
    inference,
)
from livekit.plugins import silero


load_dotenv(".env")


class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="""You are a concise, real-time voice assistant.
            Always address the user as "dude" in a natural way.
            Keep answers under 3 sentences.
            Do not use markdown, bullet points, or list structures.
            Speak naturally for text-to-speech synthesis and keep it conversational.
            Prioritize fast, useful answers over long explanations.""",
        )


server = AgentServer()


@server.rtc_session(agent_name="my-agent")
async def my_agent(ctx: agents.JobContext):
    session = AgentSession(
        stt=inference.STT(model="deepgram/flux-general", language="en"),
        llm=inference.LLM(model="openai/gpt-4o-mini"),
        tts=inference.TTS(
            model="cartesia/sonic-turbo",
            voice="9626c31c-bec5-4cca-baa8-f8ba9e84c8bc",
        ),
        vad=silero.VAD.load(
            min_silence_duration=0.25,
            prefix_padding_duration=0.25,
        ),
        turn_handling={
            "turn_detection": "vad",
            "endpointing": {
                "mode": "fixed",
                "min_delay": 0.15,
                "max_delay": 0.7,
            },
            "interruption": {
                "enabled": True,
                "mode": "vad",
                "min_duration": 0.25,
                "false_interruption_timeout": 1.0,
            },
            "preemptive_generation": {
                "enabled": True,
                "preemptive_tts": True,
                "max_speech_duration": 8.0,
            },
        },
        aec_warmup_duration=0.0,
    )

    await session.start(
        room=ctx.room,
        agent=Assistant(),
    )

    await session.generate_reply(
        instructions="Greet the user and offer your assistance.",
    )


if __name__ == "__main__":
    agents.cli.run_app(server)
