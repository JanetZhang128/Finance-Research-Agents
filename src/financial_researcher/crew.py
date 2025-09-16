from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai_tools import SerperDevTool
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class FinancialResearcher():
    """FinancialResearcher crew"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def researcher(self):
        return Agent(config=self.agents_config["researcher"], verbose=True, tools=[SerperDevTool()])

    @agent
    def analyst(self):
        return Agent(config=self.agents_config["analyst"], verbose=True)

    @task
    def research_task(self):
        return Task(config=self.tasks_config["research_task"], verbose=True)

    @task
    def analysis_task(self):
        return Task(config=self.tasks_config["analysis_task"], verbose=True)

    @crew
    def financial_researcher(self):
        return Crew(
            agents=[self.researcher(), self.analyst()],
            tasks=[self.research_task(), self.analysis_task()],
            process=Process.sequential,
            verbose=True,
        )
    

