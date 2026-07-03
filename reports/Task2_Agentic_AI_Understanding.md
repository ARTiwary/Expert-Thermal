# My Understanding and Experience with AI

I like learning new technologies by building real projects instead of only reading about them. Whenever I come across something new, I first understand the basic idea, build a small working project, and then keep improving it by adding more features. This is how I have learned most of my AI concepts so far.

## Agentic AI

According to my understanding, Agentic AI is an AI system that can work toward achieving a goal by making decisions, planning the next steps, and performing actions within a defined set of rules. Sometimes this can be implemented using multiple specialized agents that work together, while in other cases a single intelligent agent can perform the entire task on its own. The main idea is that the AI is not just generating responses—it is actively deciding how to achieve an objective.

In my Smart Dining Assistant project, I experimented with this concept by creating different logical agents such as a Recommendation Agent, Order Validation Agent, Multilingual Agent, Sentiment Agent, Upsell Agent, Context Memory Agent, Group Coordinator Agent, and Greeter Agent. Each agent had a specific responsibility, which helped me understand how dividing responsibilities can make an AI system more organized and easier to manage.

In my project, these agents were designed with predefined responsibilities rather than complete autonomy. My goal was to understand how an agent-based architecture works by assigning each agent a specific role, while learning that true Agentic AI is more about an AI independently planning and deciding the next steps to achieve a goal, whether it is implemented as a single intelligent agent or as multiple collaborating agents.

## Workflow AI

I understand Workflow AI as using AI as one part of a complete application workflow. AI is not the entire application; it works together with the business logic to complete a process. For example, a user gives an input, the AI understands it, generates a response or recommendation, and then the application continues with the next step, such as placing an order or updating the database.

While building my projects, I learned that AI becomes much more useful when it is integrated into an application's workflow instead of working as a standalone chatbot.

A good example from my Smart Dining Assistant project is the complete ordering process. When a customer asks for a food recommendation, the AI first understands the request, suggests suitable dishes based on the menu and the customer's budget, validates the order before submission, and then the application stores the order in the database for further processing. In this workflow, the AI is only one part of the overall process, working together with the application's business logic instead of operating independently.

## AI Copilots / Assistants

I think AI copilots or assistants are designed to help users complete tasks more easily. They answer questions, provide suggestions, guide users, and make applications more interactive without replacing the user's decisions.

I have built AI assistants in two of my projects.

The first is my **Smart Dining Assistant**, where the AI assistant, Zara, helps customers by answering menu-related questions, recommending dishes according to their budget, supporting multiple languages, validating orders before they are placed, and maintaining conversation context throughout the interaction.

The second is my personal portfolio website, where I integrated an AI assistant that answers questions about my projects, technical skills, education, experience, and availability. Instead of reading every section of my portfolio, visitors can simply ask questions and receive the information they need.

## Difference Between a Standalone AI Model and AI Integrated into a Product Workflow

From what I have learned, a standalone AI model simply responds to prompts. It generates answers based on the user's input but has no understanding of the application's business process or workflow.

When AI is integrated into a product workflow, it becomes a part of the application itself. It works with APIs, databases, authentication, user sessions, and business rules. Instead of only answering questions, it helps users complete real tasks inside the application. I believe this is where AI provides the most value because it improves both the user experience and the overall workflow.

---

# My Experience with GenAI, LLMs, RAG, AI Agents, Workflow Automation, and AI Integration

I have hands-on experience working with Generative AI and Large Language Models through my personal full-stack projects. Since the Groq API provides free access to OpenAI-compatible models, I used it to build AI-powered applications and understand how LLMs can be integrated into real products.

My main project is **Smart Dining Assistant**, a QR-based restaurant ordering system. Customers scan a QR code placed on their table, which opens the web application with the correct table number. Even if multiple customers scan the same QR code, each person gets a separate cart on their own device, allowing everyone at the table to order independently.

The AI assistant helps customers by answering menu-related questions, recommending dishes based on their budget, supporting multiple languages, validating orders before submission, and maintaining conversation context throughout the session. Building this project gave me practical experience in integrating AI with a full-stack web application.

I also integrated AI into my personal portfolio website by building an assistant that allows visitors to ask questions about me instead of manually browsing different sections. It answers questions about my projects, technical skills, education, experience, and availability, making the portfolio more interactive while demonstrating practical AI integration.

Regarding AI agents, I explored the concept by designing different logical agents with specific responsibilities inside the Smart Dining Assistant. This helped me understand how different AI components can work together instead of relying on a single prompt for every task. Although these agents followed predefined roles, building them gave me a better understanding of how agent-based AI systems are structured and how more autonomous agents could be developed in the future.

I understand the basic concept of Retrieval-Augmented Generation (RAG), where an AI model retrieves relevant information from an external knowledge source before generating a response. Although I have not yet implemented a production-level RAG system using vector databases, I understand how it works and plan to explore technologies such as embeddings, vector databases, and semantic search in future projects.

I also have experience with workflow automation where AI performs a specific task within an application's workflow. Instead of acting independently, the AI supports the overall process by understanding user input, generating recommendations, validating information, and helping users complete their tasks smoothly.

Whenever I do not have direct experience with a technology, my approach is always the same. I first understand the fundamentals, build a small working prototype, test how each component works, and then gradually add more advanced features. Going forward, I plan to explore RAG, vector databases, tool calling, workflow automation, and more autonomous AI systems by building practical projects because I believe learning by building gives me a much deeper understanding than learning only through theory.
