from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class WordsOfLife():
    """WordsOfLife crew"""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    @agent
    def biblical_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config['biblical_advisor'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def financial_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config['financial_advisor'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def physical_therapist(self) -> Agent:
        return Agent(
            config=self.agents_config['physical_therapist'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def mental_health_professional(self) -> Agent:
        return Agent(
            config=self.agents_config['mental_health_professional'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def advice_coordinator(self) -> Agent:
        return Agent(
            config=self.agents_config['advice_coordinator'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def advice_summarizer(self) -> Agent:
        return Agent(
            config=self.agents_config['advice_summarizer'], # type: ignore[index]
            verbose=True
        )

    @task 
    def direct_issue_task(self) -> Task:
        return Task(
            config=self.tasks_config['direct_issue_task'], # type: ignore[index]
            verbose=True
        )
    @task 
    def biblical_advisor_task(self) -> Task:
        return Task(
            config=self.tasks_config['biblical_advisor_task'], # type: ignore[index]
            verbose=True
        )
    @task 
    def financial_advisor_task(self) -> Task:
        return Task(
            config=self.tasks_config['financial_advisor_task'], # type: ignore[index]
            verbose=True
        )
    @task 
    def physical_therapist_task(self) -> Task:
        return Task(
            config=self.tasks_config['physical_therapist_task'], # type: ignore[index]
            verbose=True
        )
    @task 
    def mental_health_professional_task(self) -> Task:
        return Task(
            config=self.tasks_config['mental_health_professional_task'], # type: ignore[index]
            verbose=True
        )

    @task 
    def advice_task(self) -> Task:
        return Task(
            config=self.tasks_config['advice_task'], # type: ignore[index]
            verbose=True
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
            verbose=True,
        )
