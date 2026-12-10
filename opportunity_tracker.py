# File: opportunity_tracker.py
topics = []

def add_topic(topic):
    clean_topic = topic.strip()
    if not clean_topic:
        print('Please enter a valid topic.')
        return
    topics.append(clean_topic)
    print('Topic saved successfully.')

def view_topics():
    if not topics:
        print('No topics saved.')
    else:
        print('Saved Topics:')
        for number, topic in enumerate(topics, start=1):
            print(number, topic)

if __name__ == '__main__':
    add_topic('Python Programming')   # TC01
    add_topic('   ')                  # TC02
    view_topics()                     # TC03