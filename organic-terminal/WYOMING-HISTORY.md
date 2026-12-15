# OrganicOS — Wyoming voice pipeline and Nebula wake-word engineering

**Shane Collins · NovaCore · Historical engineering record published December 15, 2026**

The OrganicOS voice work brings several independently managed speech technologies together through a common communication protocol. Wake-word recognition, transcription, assistant processing and neural speech synthesis have different runtime and model dependencies, but can cooperate through Wyoming and service adapters.

## Dated development record

| Date | Engineering milestone |
| --- | --- |
| March 24, 2026 | Local openWakeWord source and wake-word development workspace preserved. |
| March 26, 2026 | Dedicated Wyoming Python environments and a Wyoming OpenAI-compatible speech adapter container recorded. The surviving adapter configuration selects Kokoro as its TTS model and directs synthesis to the separate Kokoro service. |
| March 26–27, 2026 | Home Assistant Rhasspy/Wyoming integration entries recorded. |
| March 28, 2026 | Preserved Wyoming speech event-handler source includes transcription, streaming synthesis, sentence chunking, audio conversion and Wyoming audio-event handling. |
| March 31, 2026 | Surviving Wyoming faster-whisper container created. |
| April 1, 2026 | Nebula custom ONNX wake-word model artifacts, custom-model loader source and Home Assistant Assist pipeline settings preserved. |
| April 2, 2026 (UTC) | Surviving Wyoming openWakeWord container created, with a custom model directory and a separately mounted loader file. |
| April 24, 2026 | Nebula wake-word training notes and a separate Hey Nebula ONNX model preserved for Organic Glass assistant integration. |
| May 22, 2026 | KRunner voice-input and Nebula wake-word listener service configurations preserved. |
| December 15, 2026 | Live Wyoming protocol queries verified faster-whisper and openWakeWord responses. The latter advertised the custom Nebula model. |

## A coordinated voice pipeline

Four preserved Home Assistant Assist configurations select the same basic combination: the Nebula wake word through openWakeWord, faster-whisper for speech recognition, Home Assistant conversation processing and an OpenAI-compatible TTS service. Inspection of the historical Wyoming adapter configuration confirms that the TTS service was configured for Kokoro.

The resulting architectural pattern is:

1. A wake-word engine identifies the activation phrase.
2. Wyoming carries speech events to a separately managed transcription service.
3. The assistant processes the recognized text.
4. A Wyoming-compatible speech adapter connects the response to Kokoro.
5. Synthesized speech is returned to the voice environment.

This is a significant integration milestone because the individual engines need not share one runtime, dependency tree or model framework. The Wyoming protocol and adapters provide a defined way for them to cooperate.

The preserved handler source supports both transcription and streamed synthesis events, including speech chunking and audio-event translation. This record recognizes its role in the integration without attributing all upstream handler code to OrganicOS.

## Custom Nebula wake-word development

The surviving development workspace includes custom ONNX model artifacts, training notes and a wake-word service configured with a separate model directory. A later Hey Nebula model is also preserved, with notes describing its integration into Organic Glass. The custom model directory and loader are separate from the base wake-word container.

On December 15, the live Wyoming openWakeWord service advertised Nebula alongside its standard wake-word models. This verifies that the service recognizes the custom model in its catalog; recognition accuracy was not measured during this inspection.

## Live verification — December 15, 2026

- Wyoming faster-whisper returned a valid protocol information response, identifying the tiny-int8 transcription model.
- Wyoming openWakeWord returned a valid protocol information response, listing the custom Nebula wake word.
- The separate Kokoro API successfully generated audio during the speech-service inspection.
- The historical Wyoming Kokoro adapter configuration was verified, but that adapter container was stopped. The entire Home Assistant wake-to-response pipeline was not run end to end.

## Relationship to Jellyfish

This voice architecture demonstrates the same recurring engineering philosophy as the earlier NovaCore integrations: separate specialized dependencies, define communication boundaries, and preserve cooperation between independently managed components.

The implementation uses existing Wyoming services and conventional containers as well as separate Python environments. Its relationship to the later Jellyfish half-container architecture is the design principle of dependency independence and controlled integration, rather than a claim that these historical services already used Jellyfish's Android isolation mechanism.

## Acknowledgments

Thank you to the developers of Wyoming, Rhasspy, Home Assistant, openWakeWord, Whisper, faster-whisper, Kokoro, FastKoko and the Wyoming OpenAI-compatible adapter, along with the wider upstream community. Shane Collins leads the OrganicOS configuration, custom wake-word development, integration and testing with AI-assisted engineering.

[OrganicOS home](../README.md) · [Kokoro speech integration](KOKORO-HISTORY.md) · [Independent service integration](SERVICE-INTEGRATION-HISTORY.md) · [Jellyfish history](JELLYFISH-HISTORY.md)

This record documents surviving dated artifacts and observed service behavior. Private voice samples, models, source modifications, credentials, endpoints and household configuration are not published.
