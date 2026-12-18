# NLP Fundamentals --- Task Answers

## 1. What is NLP?

**NLP (Natural Language Processing)** is a field of Artificial
Intelligence that helps computers process, analyse, understand, and
generate human language.

People communicate using languages such as English, Telugu, and Hindi.
NLP techniques help computers work with this language.

### Examples

-   **Machine translation:** translating text from one language to
    another.
-   **Sentiment analysis:** identifying whether a review is positive,
    negative, or neutral.
-   **Spam detection:** classifying unwanted messages.
-   **Chatbots:** interpreting user messages and generating responses.
-   **Text summarisation:** producing a shorter version of a document.

A simplified NLP workflow can be:

``` text
Text input
    |
    v
Text preprocessing
    |
    v
Tokenization / numerical representation
    |
    v
NLP model or algorithm
    |
    v
Prediction, analysis, or generated text
```

The exact steps depend on the NLP task. Not every NLP system uses every
step.

------------------------------------------------------------------------

## 2. What are NLU and NLG?

NLU and NLG are two important capabilities within NLP.

### NLU --- Natural Language Understanding

NLU focuses on interpreting the meaning, intent, and useful information
in human language.

**Example:**

User: "Will it rain in Hyderabad tomorrow?"

An NLU system may identify:

-   Intent: ask for a weather forecast.
-   Location: Hyderabad.
-   Time: tomorrow.
-   Requested information: chance of rain.

Common NLU tasks include intent detection, sentiment analysis, and
entity extraction.

### NLG --- Natural Language Generation

NLG focuses on producing human-readable language from information, data,
or a model's internal representation.

**Example input data:**

``` python
{
    "city": "Hyderabad",
    "temperature": 28,
    "condition": "Cloudy"
}
```

**Possible generated response:**

"Hyderabad is currently 28°C and cloudy."

### NLU vs NLG

  -----------------------------------------------------------------------
  NLU                                 NLG
  ----------------------------------- -----------------------------------
  Interprets language                 Generates language

  Extracts intent and meaning         Produces sentences or responses

  Example: identify that the user     Example: explain the forecast in
  wants a forecast                    words
  -----------------------------------------------------------------------

**Remember:** NLU is about understanding; NLG is about generating.

------------------------------------------------------------------------

## 3. What are embeddings?

An **embedding** is a learned numerical representation of data, such as
text, an image, or audio. Text embeddings are commonly represented as
vectors of floating-point numbers.

A good text embedding model is trained so that useful semantic or
contextual relationships can be reflected in the vector space.

For example, the sentences:

-   "I love programming."
-   "I enjoy coding."

may receive embeddings that are relatively close to each other because
their meanings are similar.

A sentence such as "The weather is rainy" may be farther away, depending
on the embedding model and its training.

### Where are embeddings used?

-   Semantic search
-   Retrieval-Augmented Generation (RAG)
-   Recommendation systems
-   Document similarity
-   Clustering
-   Text and image search

### Embeddings in a RAG workflow

``` text
Documents
    |
    v
Embedding model
    |
    v
Document vectors
    |
    v
Vector database

User query
    |
    v
Same embedding model
    |
    v
Query vector
    |
    v
Similarity search
    |
    v
Relevant document chunks
    |
    v
LLM generates an answer using retrieved context
```

Embeddings help retrieve information based on meaning, not only exact
keyword matches.

------------------------------------------------------------------------

## 4. What are vectors?

A **vector** is an ordered collection of numerical values. In
mathematics and machine learning, vectors can represent points,
directions, features, or other numerical information.

For example:

``` python
vector = [2, 4, 6]
```

This vector has three dimensions because it contains three values.

### Important vector concepts

-   **Dimensions:** the number of values in a vector. `[2, 4, 6]` has 3
    dimensions.
-   **Magnitude:** the mathematical length of a vector.
-   **Direction:** the direction represented by a vector in its space.
-   **Similarity:** a measure of how alike two vectors are. Cosine
    similarity is commonly used for comparing text embeddings.

For example, the magnitude of `[2, 4, 6]` is:

\[ `\sqrt{2^2 + 4^2 + 6^2}`{=tex} = `\sqrt{56}`{=tex} \]

A vector is a general mathematical data structure. Its values do not
automatically have semantic meaning.

------------------------------------------------------------------------

## 5. Embeddings vs vectors

A vector is a general ordered collection of numbers. An embedding is a
numerical representation of data produced by a method or model, usually
designed to capture useful features or relationships.

  -----------------------------------------------------------------------
  Vector                              Embedding
  ----------------------------------- -----------------------------------
  General mathematical representation Numerical representation of data

  Can contain arbitrary or manually   Usually generated by a learned
  chosen values                       model or embedding method

  Does not necessarily represent      Often designed to capture semantic
  meaning                             or contextual information

  Used throughout mathematics,        Commonly used in search,
  science, and machine learning       recommendations, and machine
                                      learning
  -----------------------------------------------------------------------

Example of a general vector:

``` python
vector = [10, 20, 30]
```

Example of a text embedding (illustrative values only):

``` python
embedding = [0.21, -0.45, 0.82, 0.13]
```

**Remember:** An embedding is represented as a vector, but not every
vector is an embedding.

------------------------------------------------------------------------

## 6. Why aren't one-hot encoding and label encoding ideal for semantic text representations?

One-hot encoding and label encoding are useful encoding techniques, but
they do not normally capture semantic similarity between words. They are
therefore not substitutes for learned text embeddings.

### A. One-hot encoding

One-hot encoding represents each category with a vector containing one
`1` and zeros elsewhere.

Suppose the vocabulary is:

``` text
Apple
Banana
Mango
```

The representations could be:

  Word     One-hot vector
  -------- ----------------
  Apple    `[1, 0, 0]`
  Banana   `[0, 1, 0]`
  Mango    `[0, 0, 1]`

#### Limitations

1.  **High dimensionality:** with a vocabulary of 50,000 unique words,
    each word needs a vector with 50,000 positions.
2.  **Sparsity:** most positions are zero.
3.  **No semantic similarity:** the representation does not show that
    apple and banana are both fruits.
4.  **No contextual understanding:** the same word receives the same
    one-hot representation regardless of how it is used.

### B. Label encoding

Label encoding assigns an integer to each category.

Example:

``` text
Apple  = 0
Banana = 1
Mango  = 2
```

#### Limitations

1.  The assigned numbers do not express the meaning of the words.
2.  A model may interpret the numbers as having an order or numerical
    relationship, even though none was intended.
3.  The encoding does not capture semantic similarity.

### Comparison

  -----------------------------------------------------------------------
  One-hot encoding                    Label encoding
  ----------------------------------- -----------------------------------
  Uses a binary vector for each       Assigns an integer to each category
  category                            

  Can create high-dimensional, sparse Uses a compact integer
  data                                representation

  Does not capture semantic           Does not capture semantic
  similarity                          similarity

  Does not impose an ordinal ranking  Can imply a misleading order if
                                      used as a numerical feature
  -----------------------------------------------------------------------

**Important:** These methods are not always bad. One-hot encoding is
useful for small categorical feature sets, and label encoding can be
suitable for ordinal categories or certain tree-based workflows. The
limitation is that neither method, by itself, learns semantic
relationships between words.

------------------------------------------------------------------------

## 7. NER vs POS

NER and POS are two different NLP tasks.

### A. NER --- Named Entity Recognition

NER identifies named entities in text and classifies them into
categories such as person, organization, and location.

**Example sentence:**

"Elon Musk founded SpaceX in the United States."

Possible NER output:

  Entity          Category
  --------------- --------------
  Elon Musk       Person
  SpaceX          Organization
  United States   Location

Common uses:

-   Extracting information from documents
-   Analysing news articles
-   Processing customer messages
-   Building knowledge graphs

### B. POS --- Part-of-Speech tagging

POS tagging identifies the grammatical role of each word in a sentence.

**Example sentence:**

"Rahul plays cricket."

Possible POS output:

  Word      Part of speech
  --------- ----------------
  Rahul     Proper noun
  plays     Verb
  cricket   Noun

Other POS categories include adjectives, adverbs, pronouns,
prepositions, and conjunctions.

### NER vs POS

  -----------------------------------------------------------------------
  NER                                 POS
  ----------------------------------- -----------------------------------
  Finds and classifies named entities Assigns grammatical tags to words

  Examples: person, organization,     Examples: noun, verb, adjective
  location                            

  Focuses on identifying entities     Focuses on grammatical function
  -----------------------------------------------------------------------

**Remember:** - NER asks: "Who or what is mentioned?" - POS asks: "What
grammatical role does this word play?"

------------------------------------------------------------------------

## 8. Implement Bag of Words (BOW)

### What is Bag of Words?

**Bag of Words (BOW)** is a text representation technique that converts
documents into numerical vectors using the frequency of words.

It builds a vocabulary of unique words and counts how often each
vocabulary word appears in each document.

BOW does not understand word meaning or preserve word order.

### Example

Consider these three sentences:

``` text
Sentence 1: I love Python
Sentence 2: I love Java
Sentence 3: Python is great
```

#### Step 1: Build the vocabulary

The unique words are:

``` text
I, love, Python, Java, is, great
```

#### Step 2: Count each word

  Sentence            I   love   Python   Java   is   great
  ----------------- --- ------ -------- ------ ---- -------
  I love Python       1      1        1      0    0       0
  I love Java         1      1        0      1    0       0
  Python is great     0      0        1      0    1       1

#### Step 3: Convert the counts into vectors

Using the vocabulary order shown in the table:

``` python
Sentence 1 = [1, 1, 1, 0, 0, 0]
Sentence 2 = [1, 1, 0, 1, 0, 0]
Sentence 3 = [0, 0, 1, 0, 1, 1]
```

Each position corresponds to one word in the vocabulary.
