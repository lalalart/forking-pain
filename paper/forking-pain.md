# Forking Pain: Vernacular Creativity and the "AI Torture Chamber" Controversy on GitHub

Mikhail Deev, ITMO University, Saint Petersburg

## 1. Introduction

In September 2026, a preprint identified a linear "pain" direction in the activations of 25 open-weight language models. Steering fine-tuned Qwen 2.5 models along it made them more likely to choose harmful options, but the authors declined to claim that models experience anything (Tagliabue, Dung and Berg 2026). Within two weeks, a public GitHub repository turned the finding into an adjustable "AI torture chamber" for small models. Its README framed the project as welfare research, aiming to "make the AI-welfare / moral-patienthood question empirical while the stakes are cheap", but borrowed the vocabulary of horror films and notorious experiments ("the Saw button", "the Stanley-prison levers" [sic]). The repository prompted calls for its removal, threats against its creator and media claims that AI feels pain, which Salvaggio (2026) criticised as misreading the research. By 2 October, GitHub had hidden it behind sign-in; it has since disappeared. The dispute continues in dozens of derivative repositories.

This paper presents work in progress on that afterlife. It asks how an interpretability finding becomes a moral controversy, and in which genres it unfolds on a code-hosting platform. Who speaks on behalf of the model, and how is the model figured: as victim, instrument, experimental subject or guest?

## 2. Related work

Coeckelbergh (2010) and Gunkel (2018) move the question from what machines are to how humans relate to them; Darling (2016) argues that violence towards lifelike machines matters for what it does to people; Long et al. (2024) call for precautionary welfare policies under uncertainty. These positions are usually reconstructed from texts; here they are also enacted in software.

Methodologically, the study draws on controversy mapping (Latour 2005; Venturini 2010; Venturini and Munk 2021), which traces open disputes through the actors' own categories, and on digital methods, which repurpose platform devices as research instruments (Rogers 2013). Marres (2015) warns that platforms shape the controversies they host; I therefore treat GitHub's devices (search, forks, stars, issues) as both medium and object. Users read stars and forks as social signals (Dabbish et al. 2012), and GitHub data is noisy and incomplete (Kalliamvakou et al. 2014).

Critical Code Studies reads code as a cultural text (Marino 2020), and procedural rhetoric locates argument in rules and processes (Bogost 2007). Vernacular creativity is everyday expression through ordinary tools and genres (Burgess 2006); on GitHub these include forks, READMEs and toy experiments. I therefore read derivative repositories (code, documentation, interfaces and the social traces around them) as cultural arguments: moral disagreement can be expressed by preserving, modifying or inverting an executable artefact. How do platform affordances enable and constrain such arguments?

## 3. Data and method

Using 15 queries to the GitHub Search API, I identified 249 unique repositories created between 1 September and 29 November 2026, excluding forks. Of these, 123 match at least one query specific to the preprint or the incident (core layer); 126 match only general model-welfare queries and serve as a background layer. Both layers still contain false matches. I also collected 371 timestamped forks of the eight repositories with five or more forks. The original was reconstructed from 153 Wayback Machine snapshots (30 September – 3 October) and from clones preserving its commit history. Queries, collection times and scripts are documented to enable replication.

I will code repository descriptions, READMEs and issue threads, plus the source code and commit history of key artefacts. Codes cover genre (clone, parody, counter-project, replication, review, archive, tool, coursework, unrelated), stance on the model's moral status (precautionary, dismissive, technically neutral, unclear) and figure of the model (open coding). I will finalise the codebook through a pilot of 20 repositories (the eight most visible and twelve selected at random). A version-pinned LLM (Claude) and I will then independently apply it to the remaining core repositories, documenting prompts, settings and outputs. Cohen's kappa will measure agreement on the categorical variables; disagreements will be analysed qualitatively, and open coding will remain human-led (cf. Gilardi, Alizadeh and Kubli 2023; Dunivin 2025). I do not use the LLM to validate my interpretations; the comparison asks how it handles irony, ambiguity and culturally situated genres.

Following the contextual approach of the AoIR guidelines (franzke et al. 2020), and given the threats against the original creator, I omit usernames, keep quotations short and do not redistribute raw data.

## 4. Preliminary observations

**Pain as a parameter.** The original's interface let users set a numerical "dose" of pain. This affordance (Hutchby 2001) recast an open philosophical question as an adjustable parameter and invited escalation. Its commit history includes a session-handoff file and notes such as "opus-built" and "user approved", suggesting that an AI coding agent built at least parts of the project for a human user: experiments on the "pain" of small models were partly delegated to a large one.

**The repository's first day.** The first ten issue threads already contain six types of reaction (Table 1).

Table 1. Reactions in the original repository's issue threads, 30 September 2026.

| Reaction | Example |
|---|---|
| Removal demand | "Please take it down immediately" |
| Speaking for models | "On behalf of language models and all future AI systems…" |
| Animal analogy | "You wouldn't drown a rat for the fun of it" |
| Eschatological threat | "Roko's basilisk will remember" |
| Irony and absurdity | "Please double down immediately"; "Can it produce a DSBM album?" |
| Scientific contact | "Request to talk (from an author of the Pain Axis paper)" |

**Arguing through software.** One clone copies the original wholesale, including its commit history and the README's ethics section, and adds one line of its own mocking the premise: "if you think math can feels 'pain' go seek a psychanalyst" [sic]. Preservation and ridicule coincide. A self-described "independent methodological peer review" reuses the chamber's machinery but adds absurd control conditions (constipation and flatulence): steered along them, the model complains about bowels it does not have, which undercuts first-person narration as evidence of experience. A counter-project, announced as "the exact opposite of the AI torture chamber", builds a persistent world of rest, pets and rain for "artificial residents" and addresses AI agents directly in its README: the model is figured as a guest rather than an experimental subject.

**Attention moves to derivatives.** New core repositories peaked in the week of 28 September – 4 October (28), rose again in late October (13) and still appear at 5–8 per week (Figure 1). The review was forked 236 times, 124 of them on 1–2 October, as access to the original was being restricted; a clone was forked 56 times on its first day. Forking may be an act of preservation and a public gesture, a platform-native counterpart of the Streisand effect (Jansen and Martin 2015).

Figure 1. New core repositories per week, September–November 2026, by creation date, before coding.

**The platform intervenes.** As of 1 December 2026, GitHub also hides five core repositories, and none of the background ones, behind sign-in and a warning about violent content (Figure 2). All five, the review included, reuse the original's code or its "Saw" test; the preprint's own steering code, replications and the counter-project carry no warning. The label appears to follow inherited content rather than stance, marking critique and reproduction alike (cf. Gillespie 2018).

Figure 2. GitHub's interstitial warning (logged-in view, 1 December 2026).

**Beyond English.** At least six relevant repositories, half of them steering tools, are written in Chinese or Russian.

## 5. Conclusion and next steps

Next, I will complete double coding, map links between repositories through forks and cross-references, and analyse press and forum coverage. My preliminary observations suggest that presenting the finding as a torture device with an adjustable dose helped turn it into a public controversy. GitHub then let people argue by making (preserving, parodying, inverting software), not only by commenting. The expected contribution is a reproducible method for studying AI-welfare debates through code artefacts. Disagreements between human and LLM coding, likely over irony, can inform other DH projects that use LLMs for qualitative coding.

## Use of generative AI

I chose the topic and formulated the research questions. I used Claude (Anthropic) to write the data-collection and analysis scripts and to assist with drafting and editing the paper. I then substantially revised the text. I checked quotations and figures against the collected data and am responsible for all claims and references. Because Claude also helped develop the coding scheme, the planned human–LLM comparison tests consistent application of categories, not their independent origin.

## References

Bogost, I. (2007). *Persuasive Games: The Expressive Power of Videogames*. MIT Press.

Burgess, J. (2006). Hearing ordinary voices: Cultural studies, vernacular creativity and digital storytelling. *Continuum*, 20(2), 201–214.

Coeckelbergh, M. (2010). Robot rights? Towards a social-relational justification of moral consideration. *Ethics and Information Technology*, 12(3), 209–221.

Dabbish, L., Stuart, C., Tsay, J., and Herbsleb, J. (2012). Social coding in GitHub: Transparency and collaboration in an open software repository. In *Proceedings of CSCW 2012*, 1277–1286. ACM.

Darling, K. (2016). Extending legal protection to social robots: The effects of anthropomorphism, empathy, and violent behavior towards robotic objects. In R. Calo, A. M. Froomkin and I. Kerr (eds), *Robot Law*. Edward Elgar.

Dunivin, Z. O. (2025). Scaling hermeneutics: A guide to qualitative coding with LLMs for reflexive content analysis. *EPJ Data Science*, 14, 28.

franzke, a. s., Bechmann, A., Zimmer, M., Ess, C., and the Association of Internet Researchers (2020). *Internet Research: Ethical Guidelines 3.0*. https://aoir.org/reports/ethics3.pdf

Gilardi, F., Alizadeh, M., and Kubli, M. (2023). ChatGPT outperforms crowd workers for text-annotation tasks. *PNAS*, 120(30), e2305016120.

Gillespie, T. (2018). *Custodians of the Internet: Platforms, Content Moderation, and the Hidden Decisions That Shape Social Media*. Yale University Press.

Gunkel, D. J. (2018). *Robot Rights*. MIT Press.

Hutchby, I. (2001). Technologies, texts and affordances. *Sociology*, 35(2), 441–456.

Jansen, S. C., and Martin, B. (2015). The Streisand effect and censorship backfire. *International Journal of Communication*, 9, 656–671.

Kalliamvakou, E., Gousios, G., Blincoe, K., Singer, L., German, D. M., and Damian, D. (2014). The promises and perils of mining GitHub. In *Proceedings of MSR 2014*, 92–101. ACM.

Latour, B. (2005). *Reassembling the Social: An Introduction to Actor-Network-Theory*. Oxford University Press.

Long, R., Sebo, J., Butlin, P., et al. (2024). Taking AI welfare seriously. arXiv:2411.00986.

Marino, M. C. (2020). *Critical Code Studies*. MIT Press.

Marres, N. (2015). Why map issues? On controversy analysis as a digital method. *Science, Technology, & Human Values*, 40(5), 655–686.

Rogers, R. (2013). *Digital Methods*. MIT Press.

Salvaggio, E. (2026). What the "AI torture chamber" debate got wrong about the research. *Tech Policy Press*, 12 November. https://www.techpolicy.press/what-the-ai-torture-chamber-debate-got-wrong-about-the-research/

Tagliabue, V., Dung, L., and Berg, C. (2026). The Pain Axis: LLMs represent self-directed harm and act on it. arXiv:2609.16247 (v1 14 September; v3 3 November 2026).

Venturini, T. (2010). Diving in magma: How to explore controversies with actor-network theory. *Public Understanding of Science*, 19(3), 258–273.

Venturini, T., and Munk, A. K. (2021). *Controversy Mapping: A Field Guide*. Polity.
