---
title: "Java - Download & Install JDK 1.6 on Windows"
description: "Download and install Oracle JDK 6 on Windows, and set JAVA_HOME and the Path"
summary: "Download and install Oracle JDK 6 on Windows, and set JAVA_HOME and the Path"
date: 2014-06-28
lastmod: 2014-06-28
tags: ["JDK", "Java"]
topic: "JDK"
featureimage: "img/tutorials/java-install.svg"
---

> [!IMPORTANT]
> **This is an older guide,** written in 2014, for JDK 1.6.0_45. JDK 6 no longer gets security updates. For a new project, use a current version, such as [JDK 25 from Eclipse Temurin](https://adoptium.net/temurin/releases/?version=25). Stuck on an old Java? [JDK 8](https://adoptium.net/temurin/releases/?version=8) is the oldest version that Temurin still has builds of.

[Java](https://www.java.com/en/) is a computer programming language that is concurrent, class-based and object-oriented. It was originally developed by James Gosling at Sun Microsystems. Java applications are compiled to bytecode (class file) that can run on any Java virtual machine (JVM) regardless of computer architecture.

Java is currently owned by the Oracle Corporation which acquired Sun Microsystems in 2010. Following tutorial will show you how to setup and configure Java 1.6 on Windows so you can develop and run Java code.

> [!TIP]
> Check following guides if you are looking to download and install [JDK 1.5](/blog/java-download-install-jdk-5-windows/), [JDK 1.7](/blog/java-download-install-jdk-7-windows/), [JDK 1.8](/blog/java-download-install-jdk-8-windows/), [JDK 1.9](/blog/java-download-install-jdk-9-windows/) or [JDK 1.10](/blog/java-download-install-jdk-10-windows/).

## JDK Download & Install

Java can be obtained from the Oracle Java download page. There are a number of [different Java packages available](https://docs.oracle.com/javaee/6/firstcup/doc/gkhoy.html), for this tutorial we will be installing Java Standard Edition (SE) on Windows.

In order to be able to compile Java code, we need the Java Development Kit (JDK) package that comes with a Java compiler. The JDK package also comes with a Java runtime environment (JRE) that is needed to run compiled Java code.

As we are installing an older Java version, you need to scroll all the way down to the bottom of the [Oracle Java download page](http://www.oracle.com/technetwork/java/javase/downloads/index.html) and click on the `Download` button in the `Java Archive` section. Then look for the `Java SE 6` link and after clicking on it, select the correct operating system under `Java SE Development Kit 6u45`.

> [!NOTE]
> Here is the direct link to [download the jdk1.6.0_45 installer for Windows 32 or 64 bit](http://www.oracle.com/technetwork/java/javase/downloads/java-archive-downloads-javase6-419409.html).

Accept the License Agreement and pick the correct download for your operating system. In this example, we will use the Windows 64 bit version.

![java 6 download jdk](java-6-download-jdk.png)

Sign in using your Oracle account (or create a new one) and the download should start. Once the download is complete, locate the `jdk-6u45-windows-x64.exe` file and double-click to run the installer.

![java 6 installer start](java-6-installer-start.png)

Click `Next` and on the following screen optionally change the installation location by clicking on the `Change...` button. In the example below the install location was changed to `'C:\Java\jdk1.6.0_45'`. From now on we will refer to this directory as: `[java_install_dir]`.

![java 6 jdk location](java-6-jdk-location.png)

Next, the installer will present the installation location of the [public JRE](https://docs.oracle.com/javase/8/docs/technotes/guides/install/windows_jdk_install.html#CHDJCCEG). We will skip this part of the installer as the JDK installed in the previous step comes with a private JRE that can run developed code. Just press `Cancel` and confirm by clicking `Yes` in the popup window.

![java 6 public jre location](java-6-public-jre-location.png)

Click `Next` and then `Close` to finish installing Java.

![java 6 installer finish](java-6-installer-finish.png)

## JDK Configuration

In order for Java applications to be able to run we need to setup a `JAVA_HOME` environment variable that will point to the Java installation directory. In addition, if we want to run Java commands from a command prompt we need to setup the `PATH` environment variable to contain the Java bin directory.

When using Windows the above parameters can be configured on the Environment Variables panel. Click on the `Windows Start` button and enter `env` without quotes as shown below.

![edit environment variables](edit-environment-variables.png)

Environment variables can be set at account level or at system level. For this example click on `Edit environment variables for your account` and following panel should appear.

![environment variables](environment-variables.png)

Click on the `New` button and enter `JAVA_HOME` as variable name and the `[java_install_dir]` as variable value. In this tutorial the installation directory is `C:\Java\jdk1.6.0_45`. Click `OK` to save.

![java 6 set home](java-6-set-home.png)

Click on the `New` button and enter `PATH` as variable name and `%JAVA_HOME%\bin` as variable value. Click `OK` to save.

> [!NOTE]
> In case a `PATH` variable is already present you can add `;%JAVA_HOME%\bin` at the end of the variable value.

![java set path](java-set-path.png)

The result should be as shown below. Click `OK` to close the environment variables panel.

![java 6 environment variables](java-6-environment-variables.png)

In order to test the above configuration, open a command prompt by clicking on the Windows Start button and typing `cmd` followed by pressing `ENTER`. A new command prompt should open in which the following command can be entered to verify the installed Java version:

```bash
java -version
```

The result should be as shown below.

![java 6 version](java-6-version.png)

This concludes the setting up and configuring JDK 1.6 on Windows.

If you found this post helpful or have any questions or remarks, please leave a comment.
