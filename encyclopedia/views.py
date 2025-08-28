from django.shortcuts import render
from markdown2 import Markdown
from . import util
import random


def convert_markdown_to_html(entry):
    content =util.get_entry(entry)
    markdowner = Markdown()
    if content == None:
        return None
    else:
        return markdowner.convert(content)


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request , title ):
    html_content = convert_markdown_to_html(title)
    if html_content == None:
        return render(request,"encyclopedia/error.html",{
            "message" : "Entry not found"
        })
    else:
        return render(request,"encyclopedia/entry.html",
            {
                "title": title,
                "content": html_content
            }
        )
    
def search(request):
    if(request.method=="POST"):
        entry_search = request.POST['q']
        html_content =convert_markdown_to_html(entry_search)
        if html_content is not None:
            return render(request,"encyclopedia/entry.html",
                {
                    "title": entry_search,
                    "content": html_content
                }
            )
        else:
            All_entries = util.list_entries()
            recomendations = []
            for entry in All_entries:
                if entry_search.lower() in entry.lower():
                    recomendations.append(entry)
            return render(request,"encyclopedia/search.html",{
                "recomendations": recomendations,
            })
        
def new_page(request):
    if request.method == "GET":
        return render(request, "encyclopedia/new.html")
    else:
        title=request.POST['title'].strip()
        content=request.POST['content']

        print(f"Saving entry with title: '{title}'")
        print(f"Content length: {len(content)}")

        titleExists = util.get_entry(title)
        if titleExists is not None:
            return render(request, "encyclopedia/error.html", {
                "message": "Title already exists. Please choose a different title."
            })
        else:
            util.save_entry(title, content)
             # Debug: Check if file was actually saved
            saved_content = util.get_entry(title)
            print(f"Retrieved content after save: {saved_content is not None}")
            html_content=convert_markdown_to_html(title)
            return render(request, "encyclopedia/entry.html",{
                "title": title,
                "content":html_content 
            })
        
def edit(request):
    if request.method == "POST":
        title = request.POST['entry_title']
        content = util.get_entry(title)
        return render(request,"encyclopedia/edit.html", {
            "title": title,
            "content": content
        })

def save_edit(request):
    if request.method == "POST":
        title = request.POST["title"]
        content = request.POST["content"]
        util.save_entry(title, content)
        html_content=convert_markdown_to_html(title)
        return render(request, "encyclopedia/entry.html",{
            "title": title,
            "content":html_content 
        })
    else:
        # Handle GET requests or redirect to appropriate page
        return 


def rando(request):
    entries = util.list_entries()
    random_entry=random.choice(entries)
    random_content = convert_markdown_to_html(random_entry)
    return render(request, "encyclopedia/entry.html",{
        "title": random_entry,
        "content":random_content
    })