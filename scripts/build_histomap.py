import json
B = {
 "philosophy": ("Ancient & Philosophical Foundations", "哲学与心性源流", "#94A3B8", "#CBD5E1"),
 "experimental": ("Experimental & Psychophysics", "实验与心理物理学", "#38BDF8", "#7DD3FC"),
 "psychoanalysis": ("Psychoanalysis & Depth Psychology", "精神分析与深度心理", "#E11D48", "#FB7185"),
 "behaviorism": ("Behaviorism & Learning", "行为主义与学习", "#F59E0B", "#FCD34D"),
 "developmental": ("Developmental & Child Psychology", "发展与儿童心理", "#34D399", "#6EE7B7"),
 "social_humanistic": ("Social & Humanistic Psychology", "社会与人本主义", "#FB923C", "#FDBA74"),
 "cognitive": ("Cognitive Revolution & Decision Science", "认知革命与决策", "#2DD4BF", "#5EEAD4"),
 "clinical_neuro": ("Clinical Psychiatry, Neuroscience & AI Mind", "临床、神经科学与 AI 心智", "#60A5FA", "#93C5FD"),
}
E = []
def m(id, year, yearLabel, branch, titleEn, titleZh, thinker, work, summaryEn, summaryZh, significance):
    E.append(dict(id=id, year=year, yearLabel=yearLabel, branch=branch, titleEn=titleEn, titleZh=titleZh, thinker=thinker, work=work,
                  summaryEn=summaryEn, summaryZh=summaryZh, significance=significance))

P, X, A, H, D, S, C, N = "philosophy", "experimental", "psychoanalysis", "behaviorism", "developmental", "social_humanistic", "cognitive", "clinical_neuro"

# ---------------- philosophy ----------------
m("confucius-analects-learning", -500, "c. 500 BCE", P, "Learning, Self-Cultivation and Ren", "孔子论学、修身与仁",
  "Confucius (孔子)", "Analects (《论语》)",
  "Joined learning with reflection and lifelong self-cultivation, and made ren (humaneness) the core of moral character, a lasting East Asian psychology of education and virtue.",
  "将学与思结合，主张终身修身，并以“仁”为道德人格的核心，形成影响深远的东亚教育与德性心理观。", 2)
m("hippocrates-sacred-disease", -400, "c. 400 BCE", P, "The Brain as Seat of the Mind", "脑为心智之所",
  "Hippocrates (Hippocratic corpus)", "On the Sacred Disease (Περὶ ἱερῆς νούσου)",
  "Argued that epilepsy, the 'sacred disease', is a natural disorder of the brain, and that pleasures, joys, laughter, grief and madness all arise from the brain.",
  "论证癫痫这一“神圣病”是脑部的自然疾病，并指出快乐、欢笑、悲伤与疯狂皆源于大脑。", 2)
m("plato-tripartite-soul", -380, "c. 380 BCE", P, "The Tripartite Soul", "灵魂三分说",
  "Plato", "Republic (Πολιτεία), Book IV; Phaedrus chariot allegory",
  "Divided the soul into reason, spirit and appetite, casting inner conflict as a struggle between parts — an early model of motivation and self-control.",
  "将灵魂分为理性、激情与欲望三部分，把内心冲突视为各部分之间的斗争，是动机与自我控制的早期模型。", 2)
m("aristotle-de-anima", -350, "c. 350 BCE", P, "De Anima: The First Systematic Psychology", "《论灵魂》：最早的系统心理学",
  "Aristotle", "De Anima (Περὶ Ψυχῆς)",
  "The first systematic treatise on the soul (psyche), analysing sensation, imagination, memory and intellect as functions of living beings.",
  "第一部系统论述灵魂（psyche）的著作，将感觉、想象、记忆与理智分析为生命体的功能。", 3)
m("mencius-human-nature-good", -320, "c. 320 BCE", P, "Human Nature Is Good", "孟子性善论",
  "Mencius (孟子)", "Mencius (《孟子》)",
  "Held that humans are born with the 'four beginnings' — compassion, shame, courtesy and right-wrong — a theory of innate moral psychology.",
  "提出人皆有恻隐、羞恶、辞让、是非“四端”，构成一种先天道德心理观。", 2)
m("xunzi-human-nature-bad", -250, "c. 250 BCE", P, "Human Nature Is Unformed; Learning Shapes It", "荀子性恶与化性起伪",
  "Xunzi (荀子)", "Xunzi (《荀子》), chapter 'Xing E' (性恶)",
  "Argued that human nature is uncultivated and that goodness comes from deliberate effort (wei), ritual and learning — an early nature-versus-nurture position.",
  "主张人性本恶、善出于“伪”，须靠礼义教化与学习而成，是早期的先天与后天之辩。", 2)
m("huangdi-neijing-emotions", -200, "c. 200 BCE", P, "Emotions, Organs and the Heart-Mind", "《黄帝内经》情志与心神",
  "Huangdi Neijing tradition (《黄帝内经》)", "Huangdi Neijing (《黄帝内经·素问》《灵枢》)",
  "Linked the seven emotions (joy, anger, worry, thought, sadness, fear, fright) to the organs and located mental activity in the heart-mind (心), a lasting East Asian model of mind-body unity.",
  "将喜、怒、忧、思、悲、恐、惊七情与脏腑相联系，并以“心”主神明，形成影响深远的东方身心合一观。", 2)
m("galen-temperaments", 170, "c. 170 CE", P, "Humours, Temperaments and the Brain", "体液、气质与脑",
  "Galen of Pergamon", "On the Doctrines of Hippocrates and Plato; The Soul's Dependence on the Body",
  "Placed the ruling faculty in the brain, not the heart, and systematised the four humours into temperaments (sanguine, choleric, melancholic, phlegmatic) that shaped personality theory for centuries.",
  "将主导功能归于脑而非心脏，并把四种体液系统化为多血、胆汁、抑郁、黏液四种气质，影响人格理论数百年。", 2)
m("augustine-memory-introspection", 400, "c. 400 CE", P, "Introspection and the 'Palace of Memory'", "内省与“记忆的殿堂”",
  "Augustine of Hippo", "Confessions (Confessiones), Book X",
  "Turned inward to examine memory, will and the inner life, establishing introspection as a route to knowledge of the mind.",
  "转向内心审视记忆、意志与内在生活，确立了内省作为认识心灵之途径的地位。", 1)
m("avicenna-floating-man", 1025, "c. 1025", P, "The Floating Man and Inner Senses", "“悬浮人”与内感官",
  "Ibn Sina (Avicenna)", "The Book of Healing (Kitāb al-Shifāʾ), 'On the Soul'; Canon of Medicine (al-Qānūn fī al-Ṭibb, 1025)",
  "The floating-man thought experiment argued for immediate self-awareness independent of the senses, and his medical psychology mapped internal senses such as estimation and memory.",
  "“悬浮人”思想实验论证了不依赖感官的直接自我意识，其医学心理学还描绘了估量与记忆等内感官。", 2)
m("descartes-passions", 1649, "1649", P, "Mind-Body Dualism and the Passions", "心物二元论与激情",
  "René Descartes", "The Passions of the Soul (Les Passions de l'âme)",
  "Separated thinking mind from extended body and explained emotions through the interaction of body and soul, framing the mind-body problem for modern psychology.",
  "将思维的心灵与广延的身体分离，并以身体与灵魂的相互作用解释情绪，为近代心理学奠定了心身问题的框架。", 3)
m("locke-essay-tabula-rasa", 1690, "1690", P, "Empiricism and the Blank Slate", "经验主义与白板说",
  "John Locke", "An Essay Concerning Human Understanding",
  "Rejected innate ideas and argued that all knowledge comes from sensation and reflection, founding British empiricism and associationist psychology.",
  "否定天赋观念，主张一切知识来自感觉与反省，开创英国经验主义与联想主义心理学。", 3)
m("hume-association", 1739, "1739", P, "Laws of Association", "联想律",
  "David Hume", "A Treatise of Human Nature",
  "Explained how ideas connect through resemblance, contiguity and cause and effect, giving associationism its classic principles.",
  "以相似、时空接近与因果三条原则解释观念如何联结，奠定联想主义的经典法则。", 2)
m("kant-critique-psychology", 1781, "1781", P, "The Mind Structures Experience", "心灵构造经验",
  "Immanuel Kant", "Critique of Pure Reason (Kritik der reinen Vernunft)",
  "Argued that the mind contributes a priori forms such as space, time and causality to experience, while doubting that psychology could become an exact science.",
  "主张心灵以空间、时间、因果等先天形式构造经验，同时怀疑心理学能否成为精确科学。", 2)
m("gall-phrenology", 1808, "1808", P, "Phrenology and Brain Localization", "颅相学与脑功能定位",
  "Franz Joseph Gall (with Johann Spurzheim)", "Lectures and writings on cranioscopy / organology, from 1796; Anatomie et physiologie du système nerveux (1810–1819)",
  "Proposed that mental faculties are localized in distinct brain regions. Although reading character from skull shape was discredited, the localization idea drove later brain science.",
  "提出心理官能定位于不同脑区的观点。尽管通过颅骨形状判断性格的做法后来被否定，但功能定位思想推动了后世脑科学。", 2)

# ---------------- experimental ----------------
m("weber-just-noticeable-difference", 1834, "1834", X, "Weber's Law and the Just-Noticeable Difference", "韦伯定律与最小可觉差",
  "Ernst Heinrich Weber", "De Pulsu, Resorptione, Auditu et Tactu (1834); 'Der Tastsinn und das Gemeingefühl' (1846)",
  "Showed that the smallest detectable difference between stimuli is a constant fraction of their magnitude, the first quantitative law linking physical stimulus and sensation.",
  "发现能觉察到的最小刺激差异是刺激强度的恒定比例，这是连接物理刺激与感觉的第一条定量定律。", 2)
m("helmholtz-nerve-speed", 1850, "1850", X, "Measuring the Speed of Nerve Conduction", "测量神经传导速度",
  "Hermann von Helmholtz", "Preliminary report on the propagation velocity of nerve excitation (frog experiments, 1850)",
  "Measured the speed of the nerve impulse, showing that mental and neural processes take time and can be measured.",
  "测量出神经冲动的传导速度，表明心理与神经过程需要时间且可以被测量。", 2)
m("fechner-psychophysics", 1860, "1860", X, "Founding Psychophysics", "心理物理学创立",
  "Gustav Theodor Fechner", "Elements of Psychophysics (Elemente der Psychophysik)",
  "Related stimulus intensity to sensation strength logarithmically and introduced methods still used to measure thresholds, making the mind measurable.",
  "以对数关系连接刺激强度与感觉强度，并提出沿用至今的阈限测量方法，使心灵成为可测量的对象。", 3)
m("wundt-leipzig-laboratory", 1879, "1879", X, "The First Psychology Laboratory", "第一个心理学实验室",
  "Wilhelm Wundt", "Psychology laboratory, University of Leipzig",
  "Founded the first laboratory devoted to experimental psychology, conventionally marking psychology's emergence as an independent science.",
  "创建了第一个专门从事实验心理学研究的实验室，通常被视为心理学成为独立科学的标志。", 3)
m("ebbinghaus-memory", 1885, "1885", X, "The Forgetting Curve", "遗忘曲线",
  "Hermann Ebbinghaus", "On Memory (Über das Gedächtnis)",
  "Used nonsense syllables to study learning and forgetting experimentally, plotting the forgetting curve and showing higher mental processes can be measured.",
  "用无意义音节对学习与遗忘进行实验研究，绘制出遗忘曲线，证明高级心理过程同样可以测量。", 3)
m("james-principles", 1890, "1890", X, "The Principles of Psychology", "《心理学原理》",
  "William James", "The Principles of Psychology",
  "A landmark synthesis presenting consciousness as a continuous 'stream of thought' and founding American functionalism.",
  "一部里程碑式的综合著作，将意识描述为连续的“思想流”，奠定了美国机能主义的基础。", 3)
m("titchener-structuralism", 1898, "1898", X, "Structuralism Named", "构造主义的命名",
  "Edward Bradford Titchener", "'The Postulates of a Structural Psychology', Psychological Review",
  "Defined structuralism as the analysis of consciousness into elementary sensations, images and feelings through trained introspection.",
  "将构造主义界定为通过训练有素的内省，把意识分析为基本感觉、意象与情感。", 2)
m("binet-simon-scale", 1905, "1905", X, "The First Intelligence Test", "第一个智力测验",
  "Alfred Binet & Théodore Simon", "Binet–Simon scale, 'Méthodes nouvelles pour le diagnostic du niveau intellectuel des anormaux'",
  "Created the first practical intelligence scale to identify schoolchildren needing extra help, introducing the idea of mental age.",
  "编制了第一个实用智力量表，用于识别需要额外帮助的学童，并提出“心理年龄”概念。", 3)
m("wertheimer-phi-gestalt", 1912, "1912", X, "The Phi Phenomenon and Gestalt Psychology", "似动现象与格式塔心理学",
  "Max Wertheimer (with Wolfgang Köhler & Kurt Koffka)", "'Experimentelle Studien über das Sehen von Bewegung'",
  "Showed that apparent motion arises from stationary stimuli, launching Gestalt psychology's claim that the whole is different from the sum of its parts.",
  "证明静止刺激能产生似动知觉，由此开启格式塔心理学“整体不同于部分之和”的主张。", 3)
m("spearman-general-intelligence", 1904, "1904", X, "General Intelligence (g)", "一般智力因素 g",
  "Charles Spearman", "'General Intelligence, Objectively Determined and Measured', American Journal of Psychology",
  "Used factor analysis to argue that diverse mental tests share a general factor g, shaping a century of intelligence research.",
  "运用因素分析论证各种心理测验共享一个一般因素 g，影响了此后一个世纪的智力研究。", 2)
m("lashley-equipotentiality", 1929, "1929", X, "Brain Mechanisms and Intelligence", "脑机制与智能",
  "Karl Lashley", "Brain Mechanisms and Intelligence",
  "Found that memory loss depended more on how much cortex was removed than where, proposing mass action and equipotentiality.",
  "发现记忆丧失更多取决于切除皮层的多少而非位置，提出整体活动与等势原理。", 2)

# ---------------- psychoanalysis ----------------
m("charcot-hypnosis-hysteria", 1885, "1885", A, "Hypnosis and Hysteria at the Salpêtrière", "萨尔佩特里埃的催眠与癔症",
  "Jean-Martin Charcot", "Clinical demonstrations and lectures at the Salpêtrière, Paris",
  "Used hypnosis to study hysteria and treated it as a neurological condition, influencing the young Freud who studied with him in 1885–86.",
  "运用催眠研究癔症并将其视为神经系统疾病，影响了1885—86年随他学习的青年弗洛伊德。", 2)
m("breuer-freud-hysteria", 1895, "1895", A, "Studies on Hysteria", "《癔症研究》",
  "Josef Breuer & Sigmund Freud", "Studies on Hysteria (Studien über Hysterie)",
  "Presented the 'talking cure' developed with Anna O. and argued that hysterical symptoms stem from repressed memories, the seed of psychoanalysis.",
  "介绍了与安娜·O.共同发展的“谈话疗法”，认为癔症症状源于被压抑的记忆，成为精神分析的萌芽。", 2)
m("freud-dreams", 1900, "1900 (published November 1899)", A, "The Interpretation of Dreams", "《梦的解析》",
  "Sigmund Freud", "The Interpretation of Dreams (Die Traumdeutung)",
  "Proposed that dreams are disguised wish-fulfilments and the 'royal road' to the unconscious, founding psychoanalytic theory.",
  "提出梦是被伪装的愿望满足，是通往潜意识的“捷径”，奠定了精神分析理论。", 3)
m("freud-three-essays", 1905, "1905", A, "Psychosexual Development", "性心理发展理论",
  "Sigmund Freud", "Three Essays on the Theory of Sexuality (Drei Abhandlungen zur Sexualtheorie)",
  "Set out the stages of psychosexual development and the idea of infantile sexuality, a cornerstone and controversy of psychoanalysis.",
  "阐述了性心理发展阶段与幼儿性欲的观点，是精神分析的基石，也是争议焦点。", 2)
m("adler-individual-psychology", 1911, "1911", A, "Break with Freud and Individual Psychology", "与弗洛伊德决裂与个体心理学",
  "Alfred Adler", "Resignation from the Vienna Psychoanalytic Society (1911); The Neurotic Constitution (1912)",
  "Left Freud's circle and founded individual psychology, stressing inferiority feelings, compensation and striving for superiority.",
  "离开弗洛伊德阵营并创立个体心理学，强调自卑感、补偿与追求优越。", 2)
m("jung-symbols-transformation", 1912, "1912", A, "Analytical Psychology Begins", "分析心理学的开端",
  "Carl Gustav Jung", "Wandlungen und Symbole der Libido (1912; later Symbols of Transformation, 1952)",
  "Diverged from Freud's libido theory and opened the way to analytical psychology, with its collective unconscious and archetypes.",
  "与弗洛伊德的力比多理论分道扬镳，开启了以集体潜意识与原型为核心的分析心理学。", 2)
m("freud-ego-and-id", 1923, "1923", A, "The Structural Model: Id, Ego, Superego", "结构模型：本我、自我、超我",
  "Sigmund Freud", "The Ego and the Id (Das Ich und das Es)",
  "Reorganised the psyche into id, ego and superego, shifting psychoanalysis toward ego psychology.",
  "将心灵重新划分为本我、自我与超我，使精神分析转向自我心理学。", 2)
m("klein-object-relations", 1932, "1932", A, "Play Technique and Object Relations", "游戏疗法与客体关系",
  "Melanie Klein", "The Psycho-Analysis of Children (Die Psychoanalyse des Kindes)",
  "Developed play as a way to analyse young children and laid foundations of object relations theory.",
  "发展出以游戏分析幼儿的方法，为客体关系理论奠定基础。", 2)
m("anna-freud-defense", 1936, "1936", A, "The Ego and Defense Mechanisms", "自我与防御机制",
  "Anna Freud", "The Ego and the Mechanisms of Defence (Das Ich und die Abwehrmechanismen)",
  "Systematised the ego's defence mechanisms and advanced child psychoanalysis.",
  "系统整理了自我的防御机制，并推动了儿童精神分析的发展。", 2)
m("horney-neurosis-culture", 1937, "1937", A, "Culture, Anxiety and Neurosis", "文化、焦虑与神经症",
  "Karen Horney", "The Neurotic Personality of Our Time",
  "Argued that neurosis grows from cultural conditions and basic anxiety, challenging Freud's views on women and instinct.",
  "认为神经症源于文化环境与基本焦虑，挑战了弗洛伊德关于女性与本能的观点。", 2)
m("erikson-childhood-society", 1950, "1950", A, "Eight Stages of Psychosocial Development", "心理社会发展八阶段",
  "Erik Erikson", "Childhood and Society",
  "Extended development across the whole lifespan in eight psychosocial stages, and popularised the concept of identity crisis.",
  "将发展扩展到整个生命历程，提出心理社会八阶段，并使“认同危机”概念广为人知。", 3)
m("winnicott-transitional-objects", 1953, "1953 (first presented 1951)", A, "Transitional Objects", "过渡性客体",
  "Donald Winnicott", "'Transitional Objects and Transitional Phenomena', International Journal of Psychoanalysis",
  "Described how a child's blanket or toy bridges inner and outer reality, introducing the 'good-enough mother' and holding environment.",
  "描述儿童的毯子或玩具如何连接内心与外部现实，并提出“足够好的母亲”与抱持性环境。", 2)
m("lacan-rome-discourse", 1953, "1953", A, "Lacan: The Unconscious Structured Like a Language", "拉康：潜意识像语言一样被结构",
  "Jacques Lacan", "'The Function and Field of Speech and Language in Psychoanalysis' (Rome Discourse)",
  "Reinterpreted Freud through structural linguistics, arguing the unconscious is structured like a language and launching a return to Freud.",
  "借助结构语言学重新诠释弗洛伊德，提出潜意识像语言一样被结构，发起“回到弗洛伊德”运动。", 2)
m("thorndike-law-of-effect", 1898, "1898", H, "The Law of Effect", "效果律",
  "Edward Thorndike", "Animal Intelligence (doctoral dissertation); puzzle-box experiments with cats",
  "Showed cats learn by trial and error, and that responses followed by satisfaction are strengthened — the law of effect.",
  "通过猫的迷箱实验表明学习来自试误，且带来满足的反应会被加强，即效果律。", 3)
m("pavlov-conditioned-reflexes", 1904, "1904 (Nobel Prize; Conditioned Reflexes, 1927)", H, "Classical Conditioning", "经典条件反射",
  "Ivan Pavlov", "Nobel lecture and research on conditioned reflexes; Conditioned Reflexes (1927)",
  "Discovered that a neutral stimulus paired with food comes to trigger salivation, establishing classical conditioning.",
  "发现与食物配对的中性刺激最终能单独引发唾液分泌，确立了经典条件反射。", 3)
m("watson-behaviorist-manifesto", 1913, "1913", H, "The Behaviorist Manifesto", "行为主义宣言",
  "John B. Watson", "'Psychology as the Behaviorist Views It', Psychological Review",
  "Declared psychology a purely objective science of behaviour, rejecting introspection and launching behaviorism.",
  "宣称心理学是一门纯粹客观的行为科学，摒弃内省法，开启行为主义运动。", 3)
m("watson-rayner-little-albert", 1920, "1920", H, "Little Albert", "小阿尔伯特实验",
  "John B. Watson & Rosalie Rayner", "'Conditioned Emotional Reactions', Journal of Experimental Psychology",
  "Conditioned an infant to fear a white rat, arguing that emotional fears can be learned; the study is now also a landmark ethics case.",
  "使一名婴儿对白鼠产生恐惧，论证情绪性恐惧可以习得；该研究如今也是重要的伦理案例。", 2)
m("tolman-purposive-behavior", 1932, "1932", H, "Purposive Behaviorism", "目的性行为主义",
  "Edward C. Tolman", "Purposive Behavior in Animals and Men",
  "Argued that behaviour is goal-directed and that rats learn expectations, bridging behaviorism and cognition.",
  "主张行为是有目的的，老鼠会学习预期，在行为主义与认知之间架起桥梁。", 2)
m("skinner-behavior-of-organisms", 1938, "1938", H, "Operant Conditioning", "操作性条件反射",
  "B. F. Skinner", "The Behavior of Organisms",
  "Distinguished operant from respondent behaviour and described reinforcement schedules using the Skinner box.",
  "区分操作性与应答性行为，并借助斯金纳箱描述强化程式。", 3)
m("tolman-cognitive-maps", 1948, "1948", H, "Cognitive Maps in Rats and Men", "老鼠与人的认知地图",
  "Edward C. Tolman", "'Cognitive Maps in Rats and Men', Psychological Review",
  "Showed latent learning and that rats build internal 'cognitive maps', a key precursor of the cognitive revolution.",
  "证明了潜伏学习，并表明老鼠会构建内在“认知地图”，是认知革命的重要先声。", 2)
m("skinner-walden-two", 1948, "1948", H, "Walden Two", "《沃尔登第二》",
  "B. F. Skinner", "Walden Two",
  "A utopian novel imagining a community designed through behavioural engineering, bringing behaviorism into public debate.",
  "一部构想以行为工程设计社群的乌托邦小说，使行为主义进入公众讨论。", 1)
m("bandura-bobo-doll", 1961, "1961", H, "The Bobo Doll Experiment", "波波玩偶实验",
  "Albert Bandura, Dorothea Ross & Sheila Ross", "'Transmission of Aggression through Imitation of Aggressive Models'",
  "Showed children imitate aggressive adult models, demonstrating observational learning.",
  "表明儿童会模仿成人的攻击行为，证明了观察学习的存在。", 3)
m("seligman-learned-helplessness", 1967, "1967", H, "Learned Helplessness", "习得性无助",
  "Martin E. P. Seligman & Steven F. Maier", "'Failure to Escape Traumatic Shock', Journal of Experimental Psychology",
  "Found that animals exposed to uncontrollable shocks later failed to escape avoidable ones, a model later linked to depression.",
  "发现经历不可控电击的动物之后无法逃离可避免的电击，这一模型后来与抑郁症相联系。", 2)
m("bandura-social-learning", 1977, "1977", H, "Social Learning Theory and Self-Efficacy", "社会学习理论与自我效能",
  "Albert Bandura", "Social Learning Theory (1977); 'Self-efficacy: Toward a Unifying Theory of Behavioral Change' (1977)",
  "Integrated observational learning with cognition and introduced self-efficacy, people's belief in their ability to succeed.",
  "将观察学习与认知整合，并提出自我效能，即人们对自己能否成功的信念。", 2)

# ---------------- developmental ----------------
m("darwin-baby-biography", 1877, "1877", D, "A Biographical Sketch of an Infant", "婴儿传记式观察",
  "Charles Darwin", "'A Biographical Sketch of an Infant', Mind",
  "Darwin's diary observations of his son Doddy pioneered the baby biography method in child study.",
  "达尔文对儿子多迪的日记式观察开创了儿童研究中的婴儿传记法。", 2)
m("hall-adolescence", 1904, "1904", D, "Adolescence as a Stage", "青春期作为一个发展阶段",
  "G. Stanley Hall", "Adolescence: Its Psychology and Its Relations to Physiology, Anthropology, Sociology, Sex, Crime, Religion and Education",
  "Established adolescence as a distinct developmental period of 'storm and stress' and launched the child-study movement in America.",
  "确立青春期为“疾风怒涛”的独特发展阶段，并在美国发起儿童研究运动。", 2)
m("montessori-casa-dei-bambini", 1907, "1907", D, "The First Casa dei Bambini", "第一所“儿童之家”",
  "Maria Montessori", "Casa dei Bambini, Rome (1907); The Montessori Method (1909)",
  "Opened a school for young children built on observation, prepared environments and self-directed activity, transforming early-childhood education.",
  "开设以观察、预备环境与自主活动为基础的幼儿学校，改变了早期儿童教育。", 2)
m("vygotsky-thought-language", 1934, "1934", D, "Thought and Language; the Zone of Proximal Development", "《思维与语言》与最近发展区",
  "Lev Vygotsky", "Thought and Language (Мышление и речь)",
  "Argued that thinking develops through language and social interaction, and introduced the zone of proximal development.",
  "主张思维通过语言与社会互动而发展，并提出“最近发展区”概念。", 3)
m("piaget-origins-intelligence", 1936, "1936", D, "The Origins of Intelligence in Children", "《儿童智力的起源》",
  "Jean Piaget", "The Origins of Intelligence in Children (La naissance de l'intelligence chez l'enfant)",
  "Traced sensorimotor intelligence in infants through close observation of his own children, founding genetic epistemology.",
  "通过对自己孩子的细致观察追溯婴儿的感知运动智力，开创发生认识论。", 3)
m("spitz-hospitalism", 1945, "1945", D, "Hospitalism", "住院症研究",
  "René Spitz", "'Hospitalism: An Inquiry into the Genesis of Psychiatric Conditions in Early Childhood'",
  "Documented developmental harm in infants deprived of emotional care in institutions, highlighting the need for affectionate caregiving.",
  "记录了机构中缺乏情感照料的婴儿所遭受的发展损害，凸显充满关爱的养育的重要性。", 2)
m("piaget-construction-reality", 1937, "1937 (English translation 1954)", D, "Constructing Reality in the Child", "儿童对现实的建构",
  "Jean Piaget", "The Construction of Reality in the Child (La construction du réel chez l'enfant, 1937)",
  "Described how children build concepts of objects, space, time and causality, central to stage theory of cognitive development.",
  "描述儿童如何建构客体、空间、时间与因果概念，是认知发展阶段理论的核心。", 2)
m("bowlby-childs-tie", 1958, "1958", D, "The Nature of the Child's Tie to His Mother", "儿童与母亲联结的本质",
  "John Bowlby", "'The Nature of the Child's Tie to His Mother', International Journal of Psychoanalysis",
  "Proposed that attachment is a primary biological need, not merely a by-product of feeding.",
  "提出依恋是一种基本的生物性需要，而不仅仅是喂养的副产品。", 3)
m("harlow-contact-comfort", 1958, "1958", D, "The Nature of Love: Contact Comfort", "爱的本质：接触安慰",
  "Harry F. Harlow", "'The Nature of Love', American Psychologist",
  "Infant monkeys preferred a soft cloth surrogate to a wire one that provided milk, showing the importance of contact comfort.",
  "幼猴更偏好柔软的布母猴，而非提供奶水的金属母猴，表明接触安慰的重要性。", 3)
m("gibson-walk-visual-cliff", 1960, "1960", D, "The Visual Cliff", "视崖实验",
  "Eleanor J. Gibson & Richard D. Walk", "The Visual Cliff, Scientific American",
  "Showed that infants and young animals avoid an apparent drop, revealing early depth perception.",
  "表明婴儿与幼小动物会避开看似的悬崖，揭示了早期深度知觉。", 2)
m("ainsworth-strange-situation", 1970, "c. 1970 (Patterns of Attachment, 1978)", D, "The Strange Situation", "陌生情境实验",
  "Mary D. Salter Ainsworth", "Strange Situation procedure; Patterns of Attachment (1978)",
  "Classified infant attachment as secure, avoidant or ambivalent/resistant through brief separations and reunions.",
  "通过短暂分离与重聚，将婴儿依恋分为安全型、回避型与矛盾/抗拒型。", 3)
m("bronfenbrenner-ecology", 1979, "1979", D, "Ecological Systems Theory", "生态系统理论",
  "Urie Bronfenbrenner", "The Ecology of Human Development",
  "Placed child development within nested systems from family to culture, founding the ecological approach.",
  "将儿童发展置于从家庭到文化的层层嵌套系统之中，开创生态学取向。", 2)
m("gopnik-scientist-in-crib", 1999, "1999", D, "The Scientist in the Crib", "《摇篮里的科学家》",
  "Alison Gopnik, Andrew N. Meltzoff & Patricia K. Kuhl", "The Scientist in the Crib",
  "Presented babies as active learners who form and test theories about the world, synthesising decades of infant cognition research.",
  "将婴儿描绘为会形成并检验关于世界之理论的主动学习者，综合了数十年婴儿认知研究成果。", 2)
m("dweck-mindset", 2006, "2006", D, "Mindset: Growth vs Fixed", "《终身成长》：成长型与固定型思维",
  "Carol S. Dweck", "Mindset: The New Psychology of Success",
  "Showed how beliefs about whether ability can grow shape motivation, learning and resilience, widely applied in education.",
  "阐明人们关于能力能否增长的信念如何影响动机、学习与韧性，在教育领域应用广泛。", 2)

# ---------------- social & humanistic ----------------
m("triplett-social-facilitation", 1898, "1898", S, "The First Social Psychology Experiment", "第一个社会心理学实验",
  "Norman Triplett", "'The Dynamogenic Factors in Pacemaking and Competition', American Journal of Psychology",
  "Found cyclists rode faster in competition than alone, often cited as the first experiment in social psychology.",
  "发现自行车手在竞赛中比单独骑行更快，常被视为社会心理学的第一个实验。", 2)
m("lewin-field-theory", 1936, "1936", S, "Field Theory: Behaviour as a Function of Person and Environment", "场论：行为是人与环境的函数",
  "Kurt Lewin", "Principles of Topological Psychology",
  "Expressed behaviour as B = f(P, E), founding field theory and modern experimental social psychology.",
  "以 B = f(P, E) 表示行为，创立场论与现代实验社会心理学。", 3)
m("maslow-hierarchy", 1943, "1943", S, "A Theory of Human Motivation", "人类动机理论",
  "Abraham H. Maslow", "'A Theory of Human Motivation', Psychological Review",
  "Proposed a hierarchy of needs from physiological needs to self-actualisation, a foundation of humanistic psychology.",
  "提出从生理需要到自我实现的需要层次，成为人本主义心理学的基础。", 3)
m("asch-conformity", 1951, "1951", S, "Conformity to the Group", "从众实验",
  "Solomon E. Asch", "'Effects of Group Pressure upon the Modification and Distortion of Judgments'",
  "Showed that people often conform to an obviously wrong majority when judging line lengths.",
  "表明人们在判断线段长度时，常常屈从于明显错误的多数意见。", 3)
m("rogers-client-centered", 1951, "1951", S, "Client-Centered Therapy", "来访者中心疗法",
  "Carl R. Rogers", "Client-Centered Therapy",
  "Placed empathy, unconditional positive regard and genuineness at the heart of therapy, a pillar of humanistic psychology.",
  "将共情、无条件积极关注与真诚置于治疗核心，是人本主义心理学的支柱。", 3)
m("festinger-dissonance", 1957, "1957", S, "Cognitive Dissonance", "认知失调理论",
  "Leon Festinger", "A Theory of Cognitive Dissonance",
  "Argued that holding conflicting beliefs creates discomfort that people are motivated to reduce, reshaping attitude research.",
  "认为持有相互冲突的信念会产生不适，人们会设法减轻这种不适，从而重塑态度研究。", 3)
m("milgram-obedience", 1963, "1963", S, "Obedience to Authority", "服从权威实验",
  "Stanley Milgram", "'Behavioral Study of Obedience', Journal of Abnormal and Social Psychology",
  "Found many ordinary people would administer apparently dangerous shocks when instructed by an authority; also a landmark research-ethics debate.",
  "发现许多普通人在权威指示下会施加看似危险的电击；该研究也引发了重要的研究伦理争论。", 3)
m("zimbardo-stanford-prison", 1971, "1971", S, "Stanford Prison Experiment", "斯坦福监狱实验",
  "Philip G. Zimbardo", "Stanford Prison Experiment",
  "Assigned students roles of guards and prisoners to study situational power; its methods and conclusions are now heavily debated.",
  "让学生分别扮演狱警与囚犯以研究情境权力；其方法与结论如今受到广泛质疑。", 2)
m("csikszentmihalyi-flow", 1975, "1975 (Flow, 1990)", S, "Flow", "心流",
  "Mihaly Csikszentmihalyi", "Beyond Boredom and Anxiety (1975); Flow: The Psychology of Optimal Experience (1990)",
  "Described flow, the state of deep absorption when challenge matches skill, central to positive psychology.",
  "描述了挑战与技能相匹配时的深度投入状态——心流，成为积极心理学的核心概念。", 2)
m("tajfel-social-identity", 1971, "1971", S, "Minimal Groups and Social Identity", "最小群体与社会认同",
  "Henri Tajfel, M. G. Billig, R. P. Bundy & Claude Flament", "'Social Categorization and Intergroup Behaviour'",
  "Showed that even arbitrary group divisions produce in-group favouritism, founding social identity theory.",
  "表明即使任意的群体划分也会产生内群体偏好，奠定了社会认同理论。", 2)
m("seligman-positive-psychology", 1998, "1998", S, "Positive Psychology", "积极心理学",
  "Martin E. P. Seligman", "APA Presidential Address (1998); Seligman & Csikszentmihalyi, 'Positive Psychology: An Introduction' (2000)",
  "Called for psychology to study well-being, strengths and flourishing, not only illness, launching positive psychology.",
  "呼吁心理学不仅研究疾病，也要研究幸福、优势与蓬勃发展，由此开启积极心理学。", 2)
m("haidt-emotional-dog", 2001, "2001", S, "The Emotional Dog and Its Rational Tail", "情绪之犬与理性之尾",
  "Jonathan Haidt", "'The Emotional Dog and Its Rational Tail', Psychological Review",
  "Argued that moral judgments are driven mainly by intuitions, with reasoning often serving as after-the-fact justification.",
  "主张道德判断主要由直觉驱动，推理往往只是事后的合理化。", 2)
m("turing-imitation-game", 1950, "1950", C, "Computing Machinery and Intelligence", "计算机器与智能",
  "Alan M. Turing", "'Computing Machinery and Intelligence', Mind",
  "Asked 'Can machines think?' and proposed the imitation game, inspiring cognitive science and artificial intelligence.",
  "提出“机器能思考吗？”并设计了模仿游戏，启发了认知科学与人工智能。", 3)
m("miller-magical-seven", 1956, "1956", C, "The Magical Number Seven", "神奇的数字七",
  "George A. Miller", "'The Magical Number Seven, Plus or Minus Two', Psychological Review",
  "Identified limits on short-term memory and introduced 'chunking', a landmark of the cognitive revolution of 1956.",
  "指出短时记忆的容量限制并提出“组块”概念，是1956年认知革命的标志性成果。", 3)
m("newell-simon-logic-theorist", 1956, "1956", C, "The Logic Theorist", "逻辑理论家程序",
  "Allen Newell & Herbert A. Simon", "Logic Theorist program (Dartmouth workshop era)",
  "Built a program that proved logic theorems by heuristic search, modelling human problem solving as information processing.",
  "构建了通过启发式搜索证明逻辑定理的程序，将人类问题解决建模为信息加工过程。", 2)
m("chomsky-review-skinner", 1959, "1959", C, "Chomsky's Review of Verbal Behavior", "乔姆斯基评《言语行为》",
  "Noam Chomsky", "Review of B. F. Skinner's Verbal Behavior, Language",
  "Argued that language cannot be explained by stimulus and reinforcement alone, accelerating the decline of behaviorism.",
  "论证语言无法仅用刺激与强化来解释，加速了行为主义的衰落。", 3)
m("sperling-iconic-memory", 1960, "1960", C, "The Span of Visual Memory", "视觉记忆容量",
  "George Sperling", "'The Information Available in Brief Visual Presentations', Psychological Monographs",
  "Used partial report to reveal a brief, high-capacity sensory memory (iconic memory).",
  "运用部分报告法揭示了一种短暂而高容量的感觉记忆（图像记忆）。", 2)
m("neisser-cognitive-psychology", 1967, "1967", C, "Cognitive Psychology Named", "《认知心理学》命名新领域",
  "Ulric Neisser", "Cognitive Psychology",
  "Named and synthesised the new field, defining cognition as the processes by which sensory input is transformed and used.",
  "命名并综合了这一新领域，将认知定义为感觉输入被转换与利用的过程。", 3)
m("atkinson-shiffrin-memory", 1968, "1968", C, "The Multi-Store Memory Model", "多重记忆存储模型",
  "Richard C. Atkinson & Richard M. Shiffrin", "'Human Memory: A Proposed System and Its Control Processes'",
  "Proposed sensory, short-term and long-term memory stores linked by control processes such as rehearsal.",
  "提出感觉记忆、短时记忆与长时记忆三个存储系统，并由复述等控制过程相连接。", 2)
m("loftus-eyewitness", 1974, "1974", C, "Reconstructive Eyewitness Memory", "目击者记忆的重构性",
  "Elizabeth F. Loftus & John C. Palmer", "'Reconstruction of Automobile Destruction', Journal of Verbal Learning and Verbal Behavior",
  "Showed that the wording of a question changes witnesses' memory of an accident, revealing memory's reconstructive nature.",
  "表明提问措辞会改变目击者对事故的记忆，揭示了记忆的重构性。", 2)
m("tversky-kahneman-heuristics", 1974, "1974", C, "Heuristics and Biases", "启发式与偏差",
  "Amos Tversky & Daniel Kahneman", "'Judgment under Uncertainty: Heuristics and Biases', Science",
  "Showed that people rely on heuristics such as representativeness and availability, producing systematic biases.",
  "表明人们依赖代表性、可得性等启发式进行判断，从而产生系统性偏差。", 3)
m("baddeley-hitch-working-memory", 1974, "1974", C, "Working Memory", "工作记忆模型",
  "Alan D. Baddeley & Graham Hitch", "'Working Memory', in The Psychology of Learning and Motivation",
  "Replaced the unitary short-term store with a multi-component working memory including the phonological loop and visuospatial sketchpad.",
  "以包含语音回路与视空间画板的多成分工作记忆取代单一的短时存储。", 3)
m("kahneman-tversky-prospect", 1979, "1979", C, "Prospect Theory", "前景理论",
  "Daniel Kahneman & Amos Tversky", "'Prospect Theory: An Analysis of Decision under Risk', Econometrica",
  "Modelled how people evaluate gains and losses relative to a reference point, with losses looming larger than gains; a foundation of behavioural economics.",
  "刻画人们如何相对于参照点评估得失，且损失比等量收益影响更大，成为行为经济学的基石。", 3)
m("marr-vision", 1982, "1982", C, "Levels of Analysis in Vision", "视觉的分析层次",
  "David Marr", "Vision",
  "Distinguished computational, algorithmic and implementational levels of analysis, a framework for cognitive science.",
  "区分了计算、算法与实现三个分析层次，成为认知科学的重要框架。", 2)
m("rumelhart-mcclelland-pdp", 1986, "1986", C, "Parallel Distributed Processing", "并行分布加工（联结主义）",
  "David E. Rumelhart, James L. McClelland & the PDP Research Group", "Parallel Distributed Processing: Explorations in the Microstructure of Cognition",
  "Revived connectionist neural-network models of cognition and learning, a root of modern deep learning.",
  "复兴了认知与学习的联结主义神经网络模型，是现代深度学习的源头之一。", 2)
m("damasio-descartes-error", 1994, "1994", C, "Descartes' Error: Emotion in Reason", "《笛卡尔的错误》：情绪与理性",
  "Antonio Damasio", "Descartes' Error: Emotion, Reason, and the Human Brain",
  "Argued through patients such as Phineas Gage and Elliot that emotion is essential to rational decision-making (somatic marker hypothesis).",
  "通过菲尼亚斯·盖奇与埃利奥特等病例论证情绪对理性决策不可或缺（躯体标记假说）。", 2)

# ---------------- clinical, neuro, AI ----------------
m("pinel-moral-treatment", 1793, "1793", N, "Moral Treatment and Unchaining Patients", "道德疗法与解除病人锁链",
  "Philippe Pinel", "Reforms at Bicêtre (1793) and the Salpêtrière; Treatise on Insanity (1801)",
  "Promoted humane 'moral treatment' of the mentally ill and is traditionally credited with removing chains from patients.",
  "倡导对精神疾病患者实施人道的“道德疗法”，传统上被认为解除了病人身上的锁链。", 2)
m("kraepelin-nosology", 1899, "1899 (6th ed.; Compendium 1883)", N, "Psychiatric Nosology", "精神病分类学",
  "Emil Kraepelin", "Psychiatrie: Ein Lehrbuch, 6th edition",
  "Distinguished dementia praecox (later schizophrenia) from manic-depressive illness, founding modern psychiatric classification.",
  "区分早发性痴呆（后称精神分裂症）与躁狂抑郁性精神病，奠定现代精神病分类。", 3)
m("bleuler-schizophrenia", 1911, "1911", N, "Naming Schizophrenia", "“精神分裂症”的命名",
  "Eugen Bleuler", "Dementia Praecox or the Group of Schizophrenias",
  "Coined 'schizophrenia' and described its core symptoms, moving beyond Kraepelin's view of inevitable deterioration.",
  "创造“精神分裂症”一词并描述其核心症状，超越了克雷佩林关于必然恶化的观点。", 2)
m("berger-eeg", 1924, "1924 (published 1929)", N, "The First Human EEG", "首个人体脑电图",
  "Hans Berger", "Electroencephalogram recordings (1924); 'Über das Elektrenkephalogramm des Menschen' (1929)",
  "Recorded the first human electroencephalogram, opening a window on brain activity in living people.",
  "记录了首个人体脑电图，为观察活人大脑活动打开了一扇窗。", 3)
m("moniz-lobotomy", 1936, "1936", N, "Prefrontal Leucotomy", "前额叶白质切断术",
  "António Egas Moniz (and Almeida Lima)", "First prefrontal leucotomies",
  "Introduced psychosurgery that became widely used and later condemned; a cautionary chapter in psychiatric history.",
  "开创了后来被广泛使用又遭谴责的精神外科手术，是精神病学史上的警示篇章。", 1)
m("freeman-watts-lobotomy", 1946, "1946", N, "The Transorbital Lobotomy", "经眼眶额叶切除术",
  "Walter Freeman & James W. Watts", "Transorbital 'ice-pick' lobotomy",
  "Popularised lobotomy in the United States before antipsychotic drugs arrived, now regarded as a grave ethical failure.",
  "在抗精神病药物问世前推动额叶切除术在美国流行，如今被视为严重的伦理失败。", 1)
m("hebb-organization-behavior", 1949, "1949", N, "Hebbian Learning", "赫布学习法则",
  "Donald O. Hebb", "The Organization of Behavior",
  "Proposed that neurons that fire together wire together, linking neural plasticity to learning and inspiring neural networks.",
  "提出“一起激发的神经元连接在一起”，将神经可塑性与学习联系起来，启发了神经网络研究。", 3)
m("delay-deniker-chlorpromazine", 1952, "1952", N, "Chlorpromazine and the Antipsychotic Era", "氯丙嗪与抗精神病药时代",
  "Jean Delay & Pierre Deniker", "Clinical use of chlorpromazine in psychiatry",
  "Introduced chlorpromazine for psychosis, beginning modern psychopharmacology.",
  "将氯丙嗪用于精神病治疗，开启了现代精神药理学。", 3)
m("dsm-i", 1952, "1952", N, "DSM-I Published", "《精神疾病诊断与统计手册》第一版",
  "American Psychiatric Association", "Diagnostic and Statistical Manual of Mental Disorders (DSM-I)",
  "The first DSM standardised psychiatric diagnoses in the United States.",
  "第一版DSM统一了美国的精神疾病诊断。", 2)
m("beck-cognitive-therapy", 1967, "1967 (Cognitive Therapy and the Emotional Disorders, 1976)", N, "Cognitive Therapy", "认知疗法",
  "Aaron T. Beck", "Depression: Clinical, Experimental, and Theoretical Aspects (1967)",
  "Linked depression to negative automatic thoughts and schemas, founding cognitive therapy and later CBT.",
  "将抑郁症与负性自动思维和图式联系起来，创立认知疗法，并发展为后来的认知行为疗法（CBT）。", 3)
m("rosenhan-being-sane", 1973, "1973", N, "On Being Sane in Insane Places", "在疯人院中保持清醒",
  "David L. Rosenhan", "'On Being Sane in Insane Places', Science",
  "Pseudopatients admitted to psychiatric hospitals went undetected, challenging diagnostic reliability; the study's conduct is now disputed.",
  "伪装患者入住精神病院而未被识破，挑战了诊断的可靠性；该研究的实施过程如今存在争议。", 2)
m("dsm-iii", 1980, "1980", N, "DSM-III and Descriptive Diagnosis", "DSM-III与描述性诊断",
  "American Psychiatric Association (task force chaired by Robert Spitzer)", "Diagnostic and Statistical Manual of Mental Disorders, Third Edition",
  "Introduced explicit diagnostic criteria and a multiaxial system, shifting psychiatry toward reliability and atheoretical description.",
  "引入明确的诊断标准与多轴系统，使精神病学转向可靠性与非理论化的描述。", 3)
m("ogawa-bold-fmri", 1990, "1990", N, "BOLD fMRI", "BOLD 功能磁共振成像",
  "Seiji Ogawa (with colleagues at Bell Laboratories)", "'Brain magnetic resonance imaging with contrast dependent on blood oxygenation', PNAS",
  "Discovered blood-oxygen-level-dependent contrast, enabling functional MRI of the working human brain.",
  "发现血氧水平依赖对比，使对工作中的人脑进行功能磁共振成像成为可能。", 3)
m("rizzolatti-mirror-neurons", 1992, "1992", N, "Mirror Neurons", "镜像神经元",
  "Giacomo Rizzolatti, Luciano Fadiga, Vittorio Gallese and colleagues", "'Understanding motor events: a neurophysiological study', Experimental Brain Research",
  "Found neurons in macaque premotor cortex that fire both when acting and when observing the same action.",
  "发现猕猴前运动皮层中的神经元在自己做动作和观察他人做相同动作时都会放电。", 2)
m("linehan-dbt", 1993, "1993", N, "Dialectical Behavior Therapy", "辩证行为疗法",
  "Marsha M. Linehan", "Cognitive-Behavioral Treatment of Borderline Personality Disorder",
  "Combined CBT with acceptance and mindfulness skills, creating an effective treatment for borderline personality disorder.",
  "将认知行为疗法与接纳、正念技能相结合，形成治疗边缘型人格障碍的有效方法。", 2)
m("hcp-launch", 2010, "2010", N, "Human Connectome Project", "人类连接组计划",
  "Human Connectome Project (NIH)", "Launch of the Human Connectome Project",
  "Began mapping the structural and functional connections of the healthy human brain at scale.",
  "开始大规模绘制健康人脑的结构与功能连接图谱。", 2)
m("friston-free-energy", 2010, "2010 (free-energy papers from 2005–2006)", N, "The Free-Energy Principle", "自由能原理",
  "Karl Friston", "'The free-energy principle: a unified brain theory?', Nature Reviews Neuroscience",
  "Proposed that the brain minimises surprise (free energy) through predictive processing, a unifying framework for perception and action.",
  "提出大脑通过预测加工最小化意外（自由能），为知觉与行动提供了统一框架。", 2)
m("dsm-5", 2013, "2013", N, "DSM-5", "DSM-5 发布",
  "American Psychiatric Association", "Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition",
  "Revised diagnostic categories and dropped the multiaxial system, amid debate over the boundaries of disorder.",
  "修订诊断分类并取消多轴系统，同时引发关于精神障碍边界的争论。", 2)
m("computational-psychiatry", 2012, "2012", N, "Computational Psychiatry Emerges", "计算精神病学兴起",
  "P. Read Montague, Raymond J. Dolan, Karl J. Friston & Peter Dayan", "'Computational psychiatry', Trends in Cognitive Sciences",
  "Defined a field that uses computational models to understand mental illness through mechanisms of learning, decision and belief.",
  "界定了一个运用计算模型，从学习、决策与信念机制理解精神疾病的领域。", 2)
m("binz-schulz-gpt3-cognition", 2023, "2023", N, "Using Cognitive Psychology to Understand GPT-3", "用认知心理学理解 GPT-3",
  "Marcel Binz & Eric Schulz", "'Using cognitive psychology to understand GPT-3', PNAS",
  "Applied classic cognitive experiments to a large language model, comparing its decisions, reasoning and biases with human behaviour.",
  "将经典认知实验应用于大型语言模型，比较其决策、推理与偏差和人类行为的异同。", 1)

E.sort(key=lambda e: (e["year"], e["id"]))
out = {
  "title": "History of Psychology · 3D Spiral Histomap",
  "titleZh": "《心理学史》3D 螺旋编年图",
  "inspiration": "Technology Histomap (https://technohistogram.pplx.app/#v=spiral&born=1&fy=1840)",
  "curriculumBasis": "Standard History of Psychology curricula (Schultz & Schultz; Hergenhahn & Henley; Boring; Leahey)",
  "generatedAt": "2026-12-23",
  "yearConvention": "Negative years are BCE in historical numbering (e.g. -350 = 350 BCE); no year 0 is used.",
  "fields": {
    "id": "unique slug", "year": "integer year, negative = BCE", "yearLabel": "display label",
    "branch": "one of the branch keys", "titleEn": "short English title", "titleZh": "short Chinese title",
    "thinker": "person(s) or institution", "work": "canonical book / paper / event",
    "summaryEn": "1–2 sentence English significance", "summaryZh": "1–2 sentence Chinese significance",
    "significance": "1–3, 3 = era-defining paradigm shift"
  },
  "branches": [
    {"key": k, "labelEn": v[0], "labelZh": v[1], "color": v[2], "colorLight": v[3], "lane": i}
    for i, (k, v) in enumerate(B.items())
  ],
  "spiralSuggestion": {
    "rootAxis": "c. 500 BCE to 1800 CE on a compressed log-like root (philosophy and early medicine) that flares into the coil",
    "coil": "1800 to 2026, one turn per ~25 years so the dense modern era gets room; milestones placed by year along the coil, branch = lane offset across the tube",
    "note": "Suggestion only; tune to layout"
  },
  "milestones": E,
}
json.dump(out, open("/workspace/personal-site-assets/psychology-histomap.json", "w"), ensure_ascii=False, indent=2)
print(len(E))
