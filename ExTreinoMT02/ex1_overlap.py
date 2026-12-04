def segment_relation(s1, s2):
            if s1 < s2:
                if s1[1] == s2[0]:
                    return "touching"
                elif s1[1] > s2[0]:
                    return "overlapping"
                elif s1[1] < s2[0]:
                    return "disjoint"
            else:
                s1, s2 = s2, s1
                if s1[1] == s2[0]:
                    return "touching"
                elif s1[1] > s2[0]:
                    return "overlapping"
                elif s1[1] < s2[0]:
                    return "disjoint"