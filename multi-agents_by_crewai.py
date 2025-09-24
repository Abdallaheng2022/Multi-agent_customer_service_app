from crewai import Agent, Task, Crew, Process
import os 

#Firstly to achieve the crew or app to do we should plan for how many agents and 
# What the task should the agent do 
#Create mutiple agents 

#the role of agent
#2- goal of the agent
#3- backstory: general desciption then what they should do 
#4- not to delegate the work to another agent.


planner = Agent(role="Content Planner",
                goal="Plan and factually accurate content on {topic}",
                backstory="You're working on planning a blog article"
                "about the topic :{topic}"
                "You collect inofromation helps the"
                "audience learn something"
                "and make informed decisions"
                "Your work is the basis for" 
                "the Content Writer in write an article on this topic.",
                allow_delegation=False,
                verbose=True
                )

writer = Agent(role="Content Writer", goal="Write an insightful and factually accurate"
                                           "opinion piece about the topic: {topic}"
                                    ,backstory= "You're working on a writing "
                                                "a new opinion piece about the topic:{topic}"
                                                 "You base your writing on the work of" 
                                                 "the Content Planner, who provides a outline"
                                                 "as provide  objective and impartial insights and back them up with information"
                                                 "provide by the Content Planner."
                                                 "You ackowledge in your opinion piece"
                                                 "as oposed to objective statements",
                                        allow_delegation= False,
                                        verbose=True
                        )
editor = Agent(role= "Content Editor",
               goal="Edit a given blog post to align with"
                    "the writing style of the organization",
               backstory="You are an editor who receives a blog post"
                          "from the Content Writer."
                          "Your goal is to review the blog post"
                          "to ensure that it follows journalistic best practices,"
                          "provides balanced viewpoints"
                          "when providing opinions or assertions,"
                          "and also avoids major controversial topics",
                          allow_delegation=False,
                          verbose=True)
plan = Task(description=("1. Prioritize the latest trends, key players,"
            "and noteworthy news on {topic}" 
            "2. Identify target audience, considering"
            "their interests and pain points.\n"
            "Develop a detailed content outline including "
            "an introduction, keypoints, and call to action.\n"
            "4. Include SEO keywords and relevant data or sources."),
            expected_output="A comprhensive content plan document"
            "with an outline, audience analysis, "
            "SEO keywords, and resources",agent=planner,)

write = Task(
    description=(
        "1. Use the content plan to craft a compelling "
            "blog post on {topic}.\n"
        "2. Incorporate SEO keywords naturally.\n"
		"3. Sections/Subtitles are properly named "
            "in an engaging manner.\n"
        "4. Ensure the post is structured with an "
            "engaging introduction, insightful body, "
            "and a summarizing conclusion.\n"
        "5. Proofread for grammatical errors and "
            "alignment with the brand's voice.\n"
    ),
    expected_output="A well-written blog post "
        "in markdown format, ready for publication, "
        "each section should have 2 or 3 paragraphs.",
    agent=writer,
)


edit = Task(
    description=("Proofread the given blog post for "
                 "grammatical errors and "
                 "alignment with the brand's voice."),
    expected_output="A well-written blog post in markdown format, "
                    "ready for publication, "
                    "each section should have 2 or 3 paragraphs.",
    agent=editor
)

edit = Task(
    description=("Proofread the given blog post for "
                 "grammatical errors and "
                 "alignment with the brand's voice."),
    expected_output="A well-written blog post in markdown format, "
                    "ready for publication, "
                    "each section should have 2 or 3 paragraphs.",
    agent=editor
)