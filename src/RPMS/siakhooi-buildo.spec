Name:           siakhooi-buildo
Version:        0.42.0
Release:        1%{?dist}
Summary:        powertoys for builder

License:        MIT
URL:            https://github.com/siakhooi/buildo
Source0:        https://github.com/siakhooi/%{name}/archive/refs/tags/${version}.tar.gz
BuildArch:      noarch

Requires:       bash, coreutils, siakhooi-devutils, util-linux, sed, findutils

%description
powertoys for builder

%install
%{__mkdir}   -v -p %{buildroot}%{_bindir}
%{__mkdir}   -v -p %{buildroot}%{_libdir}/buildo
%{__mkdir}   -v -p %{buildroot}/usr/share/licenses/siakhooi-buildo
%{__install} -v -m 0755 %{_topdir}/BUILD/usr/bin/* %{buildroot}%{_bindir}
%{__install} -v -m 0755 %{_topdir}/BUILD/usr/lib/buildo/* %{buildroot}%{_libdir}/buildo
%{__install} -v -m 644  %{_topdir}/BUILD/LICENSE                 %{buildroot}/usr/share/licenses/siakhooi-buildo

%files
%license LICENSE
%{_bindir}/buildo-anacron-exec
%{_bindir}/buildo-anacron-log
%{_bindir}/buildo-anacron-run
%{_bindir}/buildo-anacron-status
%{_bindir}/buildo-backup
%{_bindir}/buildo-auto-commit
%{_bindir}/buildo-checker-docker-usage
%{_bindir}/buildo-checker-path-usage
%{_bindir}/buildo-checker-space-left
%{_bindir}/buildo-config
%{_bindir}/buildo-config-edit
%{_bindir}/buildo-config-set
%{_bindir}/buildo-copy-files
%{_bindir}/buildo-docker-build
%{_bindir}/buildo-docker-build-list
%{_bindir}/buildo-docker-images
%{_bindir}/buildo-expiring
%{_bindir}/buildo-github-release-latest-get
%{_bindir}/buildo-git-fetch
%{_bindir}/buildo-git-pull
%{_bindir}/buildo-housekeep-by-age
%{_bindir}/buildo-message
%{_bindir}/buildo-prepare
%{_bindir}/buildo-proxy
%{_bindir}/buildo-pyenv
%{_bindir}/buildo-upgrade
%{_bindir}/buildo-version
%{_bindir}/buildo-jira-curl
%{_bindir}/buildo-jira-issue-get
%{_bindir}/buildo-jira-status-get
%{_bindir}/closeout
%{_bindir}/docker-clean
%{_bindir}/docker-images
%{_bindir}/docker-stats
%{_bindir}/git-clone
%{_bindir}/git-clone-run
%{_bindir}/git-local-remote
%{_bindir}/my-jira
%{_bindir}/newman-collection
%{_bindir}/pip-purge-all
%{_bindir}/repo-copy
%{_bindir}/set-terminal-title
%{_libdir}/buildo/buildo-init
%{_libdir}/buildo/buildo-init-git-functions
%{_libdir}/buildo/git-clone-completion.sh
%{_libdir}/buildo/repo-copy-completion.sh
%{_libdir}/buildo/buildo-docker-build-completion.sh

%changelog

* Sun Nov 29 2026 Siak Hooi <siakhooi@gmail.com> - 0.42.0
- Feature: git-clone-run
- Feature: git-local-remote
- Refactor: completions

* Sun Nov 15 2026 Siak Hooi <siakhooi@gmail.com> - 0.41.0
- Feature: git-clone
- Feature: closeout
- Feature: repo-copy
- Feature: set-terminal-title
- fix bug: buildo-housekeep-by-age wrongly split file names with space

* Sat Jul 25 2026 Siak Hooi <siakhooi@gmail.com> - 0.40.0
- add buildo-pyenv

* Sat May 9 2026 Siak Hooi <siakhooi@gmail.com> - 0.39.0
- buildo-git-fetch to support -c,-p options

* Wed May 6 2026 Siak Hooi <siakhooi@gmail.com> - 0.38.0
- add buildo-git-fetch

* Fri Apr 24 2026 Siak Hooi <siakhooi@gmail.com> - 0.37.1
- fix docker-clean -d

* Mon Apr 20 2026 Siak Hooi <siakhooi@gmail.com> - 0.37.0
- fix docker-clean -d
- enhancement: docker-clean -S
- enhancement: docker-clean -p

* Fri Apr 3 2026 Siak Hooi <siakhooi@gmail.com> - 0.36.0
- fix docker-clean -d
- add buildo-expiring
- add docker-stats

* Thu Apr 2 2026 Siak Hooi <siakhooi@gmail.com> - 0.35.0
- add docker-clean -d
- remove buildo-upgrade pip, poetry
- add docker-images

* Wed Apr 1 2026 Siak Hooi <siakhooi@gmail.com> - 0.34.0
- buildo-message -t option to show today's messages

* Tue Mar 17 2026 Siak Hooi <siakhooi@gmail.com> - 0.33.0
- add buildo-auto-commit

* Thu Mar 5 2026 Siak Hooi <siakhooi@gmail.com> - 0.32.0
- add -M, -N, -V options to docker-clean

* Wed Mar 4 2026 Siak Hooi <siakhooi@gmail.com> - 0.31.0
- add buildo-copy-files

* Fri Feb 2 2026 Siak Hooi <siakhooi@gmail.com> - 0.30.0
- fix buildo-backup bug
- add newman-collection

* Sat Jan 31 2026 Siak Hooi <siakhooi@gmail.com> - 0.29.0
- add docker-clean -V, remove buildo-git-pull --rebase

* Fri Jan 30 2026 Siak Hooi <siakhooi@gmail.com> - 0.28.0
- add buildo-backup, docker-clean

* Wed Jan 14 2026 Siak Hooi <siakhooi@gmail.com> - 0.27.0
- add buildo-prepare

* Tue Jan 13 2026 Siak Hooi <siakhooi@gmail.com> - 0.26.0
- buildo-docker-build to support -r resource

* Wed Dec 31 2025 Siak Hooi <siakhooi@gmail.com> - 0.25.0
- buildo-docker-build to support BUILDO_DOCKER_BUILD_HOME environment variable

* Wed Dec 31 2025 Siak Hooi <siakhooi@gmail.com> - 0.24.0
- update buildo-anacron-run add profile name option

* Tue Dec 16 2025 Siak Hooi <siakhooi@gmail.com> - 0.23.0
- buildo-anacron-exec add silent-on-success

* Mon Dec 8 2025 Siak Hooi <siakhooi@gmail.com> - 0.22.0
- my-jira -h, update buildo-housekeep-by-age

* Sat Nov 29 2025 Siak Hooi <siakhooi@gmail.com> - 0.21.0
- add buildo-housekeep-by-age

* Thu Nov 27 2025 Siak Hooi <siakhooi@gmail.com> - 0.20.0
- add buildo-git-pull

* Sat Nov 22 2025 Siak Hooi <siakhooi@gmail.com> - 0.19.2
- remove git-reset-very-hard

* Fri Nov 21 2025 Siak Hooi <siakhooi@gmail.com> - 0.19.1
- remove pip-upgrade-all

* Wed Nov 12 2025 Siak Hooi <siakhooi@gmail.com> - 0.19.0
- add buildo-upgrade, fix quote issue in buildo-jira-issue-get

* Wed Nov 05 2025 Siak Hooi <siakhooi@gmail.com> - 0.18.0
- update buildo-proxy,buildo-jira-issue-get add my-jira

* Wed Nov 05 2025 Siak Hooi <siakhooi@gmail.com> - 0.17.0
- add buildo-jira-curl, buildo-jira-{issue,status}-get

* Tue Oct 14 2025 Siak Hooi <siakhooi@gmail.com> - 0.16.0
- add buildo-checker-{docker-usage,path-usage,space-left}

* Mon Oct 13 2025 Siak Hooi <siakhooi@gmail.com> - 0.15.1
- fix buildo-anacron-exec exported environment variables

* Sat Oct 11 2025 Siak Hooi <siakhooi@gmail.com> - 0.15.0
- add buildo-anacron-{exec,log,run,status}

* Fri Oct 10 2025 Siak Hooi <siakhooi@gmail.com> - 0.14.0
- add buildo-github-release-latest-get

* Wed Oct 08 2025 Siak Hooi <siakhooi@gmail.com> - 0.12.1
- fix buildo-proxy shell, remove newline

* Tue Oct 07 2025 Siak Hooi <siakhooi@gmail.com> - 0.12.0
- add buildo-proxy

* Thu Sep 25 2025 Siak Hooi <siakhooi@gmail.com> - 0.11.1
- fix bud: buildo-message

* Wed Sep 17 2025 Siak Hooi <siakhooi@gmail.com> - 0.11.0
- add buildo_shell_prompt_for_git_repo

* Fri Sep 12 2025 Siak Hooi <siakhooi@gmail.com> - 0.10.1
- fix some scripts to source buildo-init

* Fri Sep 12 2025 Siak Hooi <siakhooi@gmail.com> - 0.10.0
- update buildo-message with -p print filename

* Wed Sep 10 2025 Siak Hooi <siakhooi@gmail.com> - 0.9.0
- add buildo-message

* Thu Jul 3 2025 Siak Hooi <siakhooi@gmail.com> - 0.8.0
- add buildo-completion

* Sun Jun 29 2025 Siak Hooi <siakhooi@gmail.com> - 0.7.0
- add git-reset-very-hard

* Sun Jun 29 2025 Siak Hooi <siakhooi@gmail.com> - 0.6.0
- initial version
