---
title: "Blogger - SyntaxHighlighter HTML Configuration"
description: "Color the code on a Blogger blog with SyntaxHighlighter"
summary: "Color the code on a Blogger blog with SyntaxHighlighter"
date: 2014-04-26
lastmod: 2014-04-26
tags: ["Blogger"]
topic: "Blogger"
featureimage: "img/tutorials/blogger-syntaxhighlighter-html-configuration.svg"
---

> [!IMPORTANT]
> **This is an older guide,** written in 2014. The site that hosted SyntaxHighlighter is gone, and its address now belongs to someone else. The screenshots still show that address: if your template loads scripts from `alexgorbatchev.com`, remove those lines. The code below loads the same files from [cdnjs](https://cdnjs.com/libraries/SyntaxHighlighter). For a new blog, use a highlighter that is still maintained, such as [highlight.js](https://highlightjs.org/).

[Blogger](https://www.blogger.com/), the blog-publishing service from Google, does not provide a syntax highlighter out of the box. This means you need to resort to third-party solutions in order to have syntax highlighting in your posts. One of those solutions is the syntax highlighter created by Alex Gorbatchev which is called [SyntaxHighlighter](https://github.com/syntaxhighlighter/syntaxhighlighter).

One of the advantages of this highlighter is that it is purely written in JavaScript and as a result, it does not need a server-side component. SyntaxHighlighter can be easily integrated into your Blogger blog as we will detail in this tutorial.

## SyntaxHighlighter Install

The first thing to do is to open the dashboard of your Blogger blog as shown below. On the left-hand side find the menu that says `Template` and click on it.

![blogger overview](blogger-overview.png)

This will open the template page of your blog. Click on the button that says `Edit HTML` in order to open up the HTML editor as shown below.

![blogger template](blogger-template.png)

Click anywhere inside the editor window and press `CTRL+F`. A search box should now appear in the upper right hand corner as shown below. In the search box enter `</head>` (without quotes) and press `ENTER`.

![blogger edit html head](blogger-edit-html-head.png)

The editor window will now jump to the end of the HTML header tag where we will add the needed style sheets and JavaScript files. The SyntaxHighlighter configuration consists out of four parts:

1. The core files
2. The SyntaxHighlighter theme
3. The specific brush(es) needed for the blog
4. The configuration script

## The core files

The core files consist out of the following JavaScript file and style sheet:

```xml
<script src="https://cdnjs.cloudflare.com/ajax/libs/SyntaxHighlighter/3.0.83/scripts/shCore.js" type="text/javascript"></script>
<link href="https://cdnjs.cloudflare.com/ajax/libs/SyntaxHighlighter/3.0.83/styles/shCore.css" rel="stylesheet" type="text/css"></link>
```

## The SyntaxHighlighter theme

There are [a number of themes available for SyntaxHighlighter](https://cdnjs.com/libraries/SyntaxHighlighter), the style sheet below is the default theme.

```xml
<link href="https://cdnjs.cloudflare.com/ajax/libs/SyntaxHighlighter/3.0.83/styles/shThemeDefault.css" rel="stylesheet" type="text/css" />
```

## The specific brush(es) needed for the blog

Depending on the structured language that needs to be highlighted, the corresponding brush needs to be imported. The cdnjs site contains [a complete list of all available brushes](https://cdnjs.com/libraries/SyntaxHighlighter). In this example we will add the brushes for `Java` and `XML`.

```xml
<script src="https://cdnjs.cloudflare.com/ajax/libs/SyntaxHighlighter/3.0.83/scripts/shBrushJava.js" type="text/javascript"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/SyntaxHighlighter/3.0.83/scripts/shBrushXml.js" type="text/javascript"></script>
```

> [!NOTE]
> Only add the needed brushes as for each page the brushes are retrieved from cdnjs and this increases your blog page load times!

## The configuration script

After all needed dependencies have been added we need to enable a specific mode for Blogger and instruct SyntaxHighlighter to highlight all code blocks found on the web page. This is done by adding a JavaScript snippet as shown below.

```xml
<script language="javascript" type="text/javascript">
    SyntaxHighlighter.config.bloggerMode = true;
    SyntaxHighlighter.all();
</script>
```

The complete script to be inserted in the Blogger template is shown below. Copy and paste right before the `</head>` tag as shown on the screenshot.

```xml
<!-- 'SyntaxHighlighter' additions START -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/SyntaxHighlighter/3.0.83/scripts/shCore.js" type="text/javascript"></script>
<link href="https://cdnjs.cloudflare.com/ajax/libs/SyntaxHighlighter/3.0.83/styles/shCore.css" rel="stylesheet" type="text/css" />
<link href="https://cdnjs.cloudflare.com/ajax/libs/SyntaxHighlighter/3.0.83/styles/shThemeDefault.css" rel="stylesheet" type="text/css" />
<script src="https://cdnjs.cloudflare.com/ajax/libs/SyntaxHighlighter/3.0.83/scripts/shBrushJava.js" type="text/javascript"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/SyntaxHighlighter/3.0.83/scripts/shBrushXml.js" type="text/javascript"></script>

<script language="javascript" type="text/javascript">
    SyntaxHighlighter.config.bloggerMode = true;
    SyntaxHighlighter.all();
</script>
<!-- 'SyntaxHighlighter' additions END -->
```

Click the `Save template` button to save the changes made to your Blogger template. This concludes the setup, in the next section, will see how to use SyntaxHighlighter.

![blogger edit html setup](blogger-edit-html-setup.png)

## SyntaxHighlighter Usage

In order to use SyntaxHighlighter we need to wrap the section to be highlighted with an XML tag called `<pre>`. This tag has one required parameter called `brush` which is the same brush that was added in section 3 of the above setup.

For this example we will add a `HelloWorld` Java class to a `<pre>` tag with a `Java` brush and a Hello World XML file to a `<pre>` tag with a `'XML'` brush. Copy the below code and paste it inside a Blogger post as shown.

> [!NOTE]
> Make sure all right angle brackets within the &lt;pre&gt; tags are HTML escaped, in other words, all < (less than character) must be replaced with "&amp;lt;" (without quotes, as shown below)!

```xml
<pre class="brush: java">
public class HelloWorld {

    public static void main(String[] args) {
        System.out.println("Hello World!");
    }
}
</pre>

<pre class="brush: xml">
&lt;?xml version="1.0" encoding="UTF-8" ?>
&lt;text>Hello World!&lt;/text>
</pre>
```

![blogger edit post](blogger-edit-post.png)

Save and publish the page and the result should look like:

![syntaxhighlighter example](syntaxhighlighter-example.png)

## SyntaxHighlighter Options

In addition to the mandatory `brush` parameter, the `<pre>` tag has a number of optional parameters. For example it is possible to highlight one or more lines to focus the reader's attention by adding the `highlight` parameter as shown below. Check out the [SyntaxHighlighter wiki](https://github.com/syntaxhighlighter/syntaxhighlighter/wiki/Configuration) for more parameters.

```xml
<pre class="brush: java; highlight: [3,4,5]">
public class HelloWorld {

    public static void main(String[] args) {
        System.out.println("Hello World!");
    }
}
</pre>
```

The result of above snippet:

![syntaxhighlighter highlight example](syntaxhighlighter-highlight-example.png)

This concludes setting up SyntaxHighlighter on Blogger. If you found this post helpful or have any questions or remarks, please leave a comment.
